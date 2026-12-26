#!/usr/bin/env python3
"""Rollback sentinel: fail when a commit silently undoes Super-Skill.

Four times (2026-10-04, 10-11, 10-18, 11-29) a stale clone pushed its old tree through
the GitHub API under a harmless title. Each was a legal fast-forward, so git accepted
it; the 10-18 one removed the V5 engine and went unnoticed for ten weeks. This check looks
at the content instead:

1. version   — SKILL.md's version may not be lower than the highest one in its history;
2. core      — files the skill cannot work without must exist once they ever existed;
3. mass loss — more than MAX_LOST files deleted versus the first parent.

A deliberate removal says so with the commit trailer ``Intentional-Removal: <reason>``
(waives 2 and 3, never 1). Exit: 0 ok · 1 rollback suspected · 2 cannot check.

    python automation/history_guard.py [REV] [--repo DIR]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

SKILL = ".claude/skills/super-skill"
CORE = [f"{SKILL}/{p}" for p in (
    "SKILL.md", "phases.json", "install.py", "engine/ss.py", "engine/gate_check.py", "hooks/hooks.json",
    "hooks/pre_tool.py", "hooks/stop_gate.py", "scripts/run_all_tests.py", "evals/bench_offline.py",
    "references/reverse-arsenal.md", "skills/reverse-arsenal/SKILL.md")]
MAX_LOST = 15
_VERSION = re.compile(rb"\*Super-Skill V(\d+(?:\.\d+)*)")
_TRAILER = re.compile(r"(?m)^Intentional-Removal:\s*\S")


class GitError(RuntimeError):
    pass


def git(repo: Path, *args: str, stdin: bytes | None = None) -> bytes:
    p = subprocess.run(["git", "-C", str(repo), *args], input=stdin, capture_output=True)
    if p.returncode != 0:
        raise GitError(f"git {args[0]}: {p.stderr.decode('utf-8', 'replace').strip()[:200]}")
    return p.stdout


def _tree(repo: Path, rev: str) -> set[str]:
    out = git(repo, "ls-tree", "-r", "-z", "--name-only", rev)
    return {p for p in out.decode("utf-8", "replace").split("\0")
            if p and "__pycache__/" not in p}


def _versions(repo: Path, revs: list[str]) -> dict[str, tuple]:
    """Version per revision, read with one ``cat-file --batch`` instead of a process each."""
    data = git(repo, "cat-file", "--batch", stdin="".join(f"{r}:{SKILL}/SKILL.md\n" for r in revs).encode())
    out, pos = {}, 0
    for rev in revs:
        end = data.index(b"\n", pos)
        header, pos = data[pos:end], end + 1
        if header.endswith(b"missing"):
            continue
        size = int(header.split()[-1])
        m = _VERSION.search(data[pos:pos + size])
        pos += size + 1
        if m:
            parts = [int(x) for x in m.group(1).split(b".")]
            out[rev] = tuple(parts + [0] * (3 - len(parts)))
    return out


def check(repo: Path, rev: str = "HEAD") -> list[str]:
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == b"true":
        raise GitError("shallow clone: full history is needed (actions/checkout fetch-depth: 0)")
    head = git(repo, "rev-parse", "--verify", f"{rev}^{{commit}}").decode().strip()
    # --full-history: default simplification hides versions that a merge or rollback dropped
    history = git(repo, "log", "--full-history", "--format=%H", head, "--", f"{SKILL}/SKILL.md").decode().split()
    versions = _versions(repo, [head] + [r for r in history if r != head])
    problems = []
    older = {r: v for r, v in versions.items() if r != head}
    if older:
        top = max(older, key=lambda r: older[r])
        mine = versions.get(head)
        if mine is None or mine < older[top]:
            shown = "V" + ".".join(map(str, mine)) if mine else "no version"
            problems.append(f"version went backwards: {shown}, but {top[:10]} already had "
                            f"V{'.'.join(map(str, older[top]))}")
    now = _tree(repo, head)
    waived = bool(_TRAILER.search(git(repo, "log", "-1", "--format=%B", head).decode("utf-8", "replace")))
    if not waived:
        ever = set(git(repo, "-c", "core.quotepath=off", "log", "--full-history", "-m", "--diff-filter=A",
                       "--name-only", "--format=", head, "--", *CORE).decode("utf-8", "replace").split("\n"))
        gone = [p for p in CORE if p in ever and p not in now]
        if gone:
            problems.append("core files missing: " + ", ".join(p[len(SKILL) + 1:] for p in gone))
        parents = git(repo, "log", "-1", "--format=%P", head).decode().split()
        if parents:
            lost = sorted(_tree(repo, parents[0]) - now)
            if len(lost) > MAX_LOST:
                problems.append(f"{len(lost)} files deleted versus {parents[0][:10]} (e.g. {', '.join(lost[:3])})")
    return problems


def main(argv=None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="detect silent rollbacks of Super-Skill")
    ap.add_argument("rev", nargs="?", default="HEAD")
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args(argv)
    try:
        problems = check(Path(args.repo), args.rev)
    except (GitError, OSError) as exc:
        print(f"history_guard: {exc}", file=sys.stderr)
        return 2
    for p in problems:
        print(f"✗ {p}")
    if problems:
        print("Looks like a stale clone overwrote newer work. Undo it with `git revert <commit>` and update "
              "that clone (`git pull`) before it runs again.")
        return 1
    print("history_guard: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
