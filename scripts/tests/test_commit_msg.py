# @path[scripts/tests/test_commit_msg.py]
"""Commit-message selection checks for merge and branch tips."""

from __future__ import annotations

import subprocess
from pathlib import Path

from commit_msg import commits_to_check, normalized_message, pull_request_tip


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


def test_pull_request_tip_uses_merge_second_parent(tmp_path: Path) -> None:
    _git(tmp_path, "init")
    _git(tmp_path, "config", "user.email", "dev@example.com")
    _git(tmp_path, "config", "user.name", "Dev")
    (tmp_path / "README.md").write_text("# Base\n", encoding="utf-8")
    _git(tmp_path, "add", "README.md")
    _git(tmp_path, "commit", "-m", "chore: create the base branch for merge tests")
    _git(tmp_path, "branch", "-M", "main")
    _git(tmp_path, "checkout", "-b", "feature")
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "lint-commit.toml").write_text(
        '[types]\nchore = "x"\n',
        encoding="utf-8",
    )
    _git(tmp_path, "add", "config/lint-commit.toml")
    _git(tmp_path, "commit", "-m", "chore: add lint-commit config for tip selection")
    feature = subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        cwd=tmp_path,
        text=True,
    ).strip()
    _git(tmp_path, "checkout", "main")
    _git(tmp_path, "merge", "--no-ff", "feature", "-m", "Merge feature into main")
    assert pull_request_tip(tmp_path) == feature
    assert commits_to_check(tmp_path) == [feature]
    assert "chore: add lint-commit config" in normalized_message(tmp_path, feature)


def test_normalized_message_preserves_blank_line_before_body(tmp_path: Path) -> None:
    _git(tmp_path, "init")
    _git(tmp_path, "config", "user.email", "dev@example.com")
    _git(tmp_path, "config", "user.name", "Dev")
    (tmp_path / "README.md").write_text("# Base\n", encoding="utf-8")
    _git(tmp_path, "add", "README.md")
    _git(
        tmp_path,
        "commit",
        "-m",
        "chore: squash merge commit",
        "-m",
        "* chore: inner commit\n\nCo-authored-by: Bot <bot@example.com>",
    )
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        cwd=tmp_path,
        text=True,
    ).strip()
    assert (
        normalized_message(tmp_path, head)
        == "chore: squash merge commit\n\n* chore: inner commit\n"
    )
