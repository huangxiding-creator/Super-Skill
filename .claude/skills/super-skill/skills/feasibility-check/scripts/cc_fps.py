#!/usr/bin/env python3
"""CC-FPS feasibility score: weighted mean + weakest-link floor (stdlib only).

    python cc_fps.py scores.json [--write FEASIBILITY_REPORT.md]

Prints JSON. ``--write`` creates the report in the form the P1 gate parses and
refuses to overwrite an existing file. Exit: 0 go · 1 fix-first/stop · 2 bad input.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

WEIGHTS = {"technical": 0.30, "economic": 0.25, "operational": 0.25, "scheduling": 0.20}
UNEVIDENCED_CAP = 0.5
FLOOR = 0.4


def evaluate(data: dict) -> dict:
    missing = [d for d in WEIGHTS if d not in data]
    if missing:
        raise ValueError(f"missing dimension(s): {', '.join(missing)}")
    dims = {}
    for name in WEIGHTS:
        entry = data[name] if isinstance(data[name], dict) else {"score": data[name]}
        raw = entry.get("score")
        if isinstance(raw, bool) or not isinstance(raw, (int, float)) or not 0 <= raw <= 1:
            raise ValueError(f"{name}: score must be a number in 0..1, got {raw!r}")
        evidence = [str(e).strip() for e in entry.get("evidence") or [] if str(e).strip()]
        score = float(raw) if evidence else min(float(raw), UNEVIDENCED_CAP)
        dims[name] = {"score": score, "claimed": float(raw), "evidence": evidence}
    # verdict on the exact value: rounding first would turn 0.6996 into a pass
    total = sum(WEIGHTS[n] * d["score"] for n, d in dims.items())
    weakest = min(dims, key=lambda n: dims[n]["score"])
    if total < 0.5:
        verdict = "stop"
    elif total + 1e-9 < 0.7 or dims[weakest]["score"] < FLOOR:
        verdict = "fix-first"
    else:
        verdict = "go"
    return {"cc_fps": int(total * 1000 + 1e-6) / 1000, "verdict": verdict, "weakest": weakest, "dimensions": dims}


def render(res: dict) -> str:
    lines = ["# Feasibility Report", "", f"CC-FPS: {res['cc_fps']:.3f}", "",
             f"Verdict: **{res['verdict']}** · weakest dimension: {res['weakest']}", "",
             "| Dimension | Weight | Score | Evidence |", "|---|---|---|---|"]
    for name, d in res["dimensions"].items():
        note = "; ".join(e.replace("|", "\\|") for e in d["evidence"]) or \
            f"none — capped from {d['claimed']:.2f}"
        lines.append(f"| {name} | {WEIGHTS[name]:.2f} | {d['score']:.2f} | {note} |")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="CC-FPS feasibility score")
    ap.add_argument("scores")
    ap.add_argument("--write", metavar="REPORT.md")
    args = ap.parse_args(argv)
    try:
        res = evaluate(json.loads(Path(args.scores).read_text(encoding="utf-8")))
        if args.write:
            with open(args.write, "x", encoding="utf-8", newline="\n") as fh:
                fh.write(render(res))
    except FileExistsError:
        print(f"{args.write} exists — not overwritten", file=sys.stderr)
        return 2
    except (OSError, ValueError, AttributeError, TypeError) as exc:
        print(f"cc_fps: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["verdict"] == "go" else 1


if __name__ == "__main__":
    sys.exit(main())
