# @path[scripts/commit_msg.py]
"""Select and normalize pull request commit messages for lint-commit."""

from __future__ import annotations

import subprocess
from pathlib import Path

CONFIG_PATH = "config/lint-commit.toml"


def repo_root() -> Path:
    """Return the repository root directory."""
    return Path(__file__).resolve().parents[1]


def _git(root: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", *args],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout


def _ref_exists(root: Path, ref: str) -> bool:
    completed = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", ref],
        cwd=root,
        check=False,
        capture_output=True,
        text=True,
    )
    return completed.returncode == 0


def _head_parents(root: Path) -> list[str]:
    return _git(root, "rev-list", "--parents", "-n", "1", "HEAD").split()


def _non_merge_commits(root: Path, range_spec: str) -> list[str]:
    return _git(root, "log", "--no-merges", "--format=%H", range_spec).split()


def pull_request_tip(root: Path | None = None) -> str:
    base = root or repo_root()
    parents = _head_parents(base)
    if len(parents) > 2:
        return parents[2]
    return parents[0]


def base_commit(root: Path, tip: str) -> str | None:
    for ref in ("origin/main", "main"):
        if _ref_exists(root, ref):
            return _git(root, "merge-base", tip, ref).strip()
    parents = _head_parents(root)
    if len(parents) > 2:
        return parents[1]
    return None


def commit_has_config(root: Path, sha: str) -> bool:
    completed = subprocess.run(
        ["git", "cat-file", "-e", f"{sha}:{CONFIG_PATH}"],
        cwd=root,
        check=False,
        capture_output=True,
        text=True,
    )
    return completed.returncode == 0


def _fallback_commits(root: Path, tip: str) -> list[str]:
    parents = _head_parents(root)
    if len(parents) > 2:
        return _non_merge_commits(root, f"{parents[1]}..{parents[2]}")
    return [tip]


def commits_to_check(root: Path | None = None) -> list[str]:
    base = root or repo_root()
    tip = pull_request_tip(base)
    merge_base = base_commit(base, tip)
    if merge_base is None:
        shas = _fallback_commits(base, tip)
    else:
        shas = _non_merge_commits(base, f"{merge_base}..{tip}")
        if not shas:
            shas = _fallback_commits(base, tip)
    return [sha for sha in shas if commit_has_config(base, sha)]


def normalized_message(root: Path, sha: str) -> str:
    message = _git(root, "log", "-1", "--pretty=%B", sha)
    authored = [
        line for line in message.splitlines() if not line.startswith("Co-authored-by:")
    ]
    while authored and not authored[-1].strip():
        authored.pop()
    return "\n".join(authored) + "\n"


def git_dir(root: Path) -> Path:
    path = Path(_git(root, "rev-parse", "--git-dir").strip())
    if not path.is_absolute():
        return root / path
    return path


def write_message_files(root: Path | None = None) -> list[Path]:
    base = root or repo_root()
    written: list[Path] = []
    message_dir = git_dir(base)
    for sha in commits_to_check(base):
        path = message_dir / f"COMMIT_EDITMSG_{sha[:12]}"
        path.write_text(normalized_message(base, sha), encoding="utf-8")
        written.append(path)
    if not written:
        raise SystemExit("no pull request commit messages found for lint-commit")
    return written
