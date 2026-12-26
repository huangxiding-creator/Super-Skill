"""Tests for cc_fps.py."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cc_fps  # noqa: E402

PHASES = Path(__file__).resolve().parents[3] / "phases.json"


def scores(t=0.8, e=0.8, o=0.8, s=0.8, evidence=("log",)):
    return {n: {"score": v, "evidence": list(evidence)}
            for n, v in zip(cc_fps.WEIGHTS, (t, e, o, s))}


def test_weights_sum_to_one():
    assert sum(cc_fps.WEIGHTS.values()) == pytest.approx(1.0)


@pytest.mark.parametrize("vals,verdict", [((0.8,) * 4, "go"), ((0.7,) * 4, "go"), ((0.6,) * 4, "fix-first"),
                                          ((0.4,) * 4, "stop"), ((1, 1, 0.3, 1), "fix-first"),
                                          ((0.699,) * 4, "fix-first")])
def test_verdicts(vals, verdict):
    assert cc_fps.evaluate(scores(*vals))["verdict"] == verdict


def test_score_without_evidence_is_capped():
    res = cc_fps.evaluate(scores(1, 1, 1, 1, evidence=()))
    assert res["cc_fps"] == 0.5 and res["verdict"] == "fix-first"


@pytest.mark.parametrize("bad", [{}, {**scores(), "technical": {"score": 1.2}}, {**scores(), "economic": {"score": "x"}},
                                 {**scores(), "economic": {"score": True}}])
def test_bad_input_is_rejected(bad):
    with pytest.raises(ValueError):
        cc_fps.evaluate(bad)


def test_cli_writes_a_report_the_p1_gate_can_read(tmp_path):
    src, out = tmp_path / "s.json", tmp_path / "FEASIBILITY_REPORT.md"
    src.write_text(json.dumps(scores()), encoding="utf-8")
    assert cc_fps.main([str(src), "--write", str(out)]) == 0
    gate = next(p for p in json.loads(PHASES.read_text(encoding="utf-8"))["phases"] if p["id"] == "P1")["gate"]
    pattern = next(c["pattern"] for c in gate if c["type"] == "regex_number")
    assert float(re.findall(pattern, out.read_text(encoding="utf-8"))[0]) == pytest.approx(0.8)
    assert cc_fps.main([str(src), "--write", str(out)]) == 2  # never overwrites
