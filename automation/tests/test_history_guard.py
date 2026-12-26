"""Tests for history_guard.py on throw-away repositories."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import history_guard as hg  # noqa: E402


@pytest.fixture
def repo(tmp_path):
    for a in (["init", "-q"], ["config", "user.email", "t@example.com"], ["config", "user.name", "t"],
              ["config", "commit.gpgsign", "false"]):
        subprocess.run(["git", "-C", str(tmp_path), *a], check=True)
    for path in hg.CORE:
        put(tmp_path, path, "x\n")
    for i in range(20):
        put(tmp_path, f"docs/{i}.md", str(i))
    version(tmp_path, "5.1.8")
    commit(tmp_path, "good")
    return tmp_path


def put(root, rel, text):
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")


def version(root, v):
    put(root, f"{hg.SKILL}/SKILL.md", f"# s\n\n*Super-Skill V{v}: x*\n")


def commit(root, msg):
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", msg], check=True)


def test_normal_release_passes(repo):
    version(repo, "5.2")
    commit(repo, "release")
    assert hg.check(repo) == []


def test_versions_compare_as_numbers(repo):
    version(repo, "5.10.0")
    commit(repo, "a")
    version(repo, "5.9.0")
    commit(repo, "b")
    assert any("backwards" in p for p in hg.check(repo))


def test_later_commits_do_not_hide_an_old_rollback(repo):
    version(repo, "4.1.16")
    (repo / hg.SKILL / "engine/ss.py").unlink()
    commit(repo, "weekly: nothing new")
    version(repo, "4.2.0")
    commit(repo, "feature on the stale base")
    problems = " ".join(hg.check(repo))
    assert "backwards" in problems and "engine/ss.py" in problems


def test_mass_deletion_needs_a_trailer(repo):
    for i in range(20):
        (repo / f"docs/{i}.md").unlink()
    commit(repo, "cleanup")
    assert any("20 files deleted" in p for p in hg.check(repo))
    subprocess.run(["git", "-C", str(repo), "commit", "-q", "--amend", "-m",
                    "cleanup\n\nIntentional-Removal: docs moved to the wiki"], check=True)
    assert hg.check(repo) == []


def test_trailer_never_waives_a_version_rollback(repo):
    version(repo, "4.0.0")
    commit(repo, "x\n\nIntentional-Removal: because")
    assert any("backwards" in p for p in hg.check(repo))


def test_shallow_clone_is_reported_not_passed(repo, tmp_path_factory):
    version(repo, "5.2.0")
    commit(repo, "r")
    dst = tmp_path_factory.mktemp("shallow") / "c"
    subprocess.run(["git", "clone", "-q", "--depth", "1", repo.resolve().as_uri(), str(dst)], check=True)
    assert hg.main(["--repo", str(dst)]) == 2
