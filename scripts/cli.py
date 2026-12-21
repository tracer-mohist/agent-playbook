"""Thin command-line entry point for handbook automation."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from playbook.catalog import repo_root
from playbook.index_gen import check_indexes, write_indexes
from playbook.lint import run_lint


def _run(command: list[str]) -> None:
    completed = subprocess.run(command, cwd=repo_root(), check=False)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def cmd_fmt() -> None:
    _run([sys.executable, "-m", "ruff", "format", "scripts"])


def cmd_fmt_check() -> None:
    _run([sys.executable, "-m", "ruff", "format", "--check", "scripts"])


def cmd_handbook_lint() -> None:
    lint_status = run_lint()
    if lint_status != 0:
        raise SystemExit(lint_status)


def cmd_lint() -> None:
    cmd_handbook_lint()
    _run([sys.executable, "-m", "ruff", "check", "scripts"])


def cmd_typecheck() -> None:
    _run([sys.executable, "-m", "mypy"])


def cmd_test() -> None:
    _run([sys.executable, "-m", "pytest"])


def cmd_gen_index(check: bool) -> None:
    if check:
        problems = check_indexes()
        if problems:
            for relative, rule in problems:
                print(f"{relative}:1: [{rule}]", file=sys.stderr)
            raise SystemExit(1)
        return
    write_indexes()


def cmd_pre_commit() -> None:
    _run([sys.executable, "-m", "pre_commit", "run", "--all-files"])


def cmd_lint_commit() -> None:
    parents = subprocess.check_output(
        ["git", "rev-list", "--parents", "-n", "1", "HEAD"],
        cwd=repo_root(),
        text=True,
    ).split()
    if len(parents) > 2:
        return
    message = subprocess.check_output(
        ["git", "log", "-1", "--pretty=%B"],
        cwd=repo_root(),
        text=True,
    )
    if message.startswith("Merge "):
        return
    lines = [line for line in message.splitlines() if line.strip()]
    authored = [line for line in lines if not line.startswith("Co-authored-by:")]
    message_path = repo_root() / ".git" / "COMMIT_EDITMSG_CHECK"
    message_path.write_text("\n".join(authored) + "\n", encoding="utf-8")
    _run(
        [
            sys.executable,
            "-m",
            "pre_commit",
            "run",
            "lint-commit",
            "--hook-stage",
            "commit-msg",
            "--commit-msg-filename",
            str(message_path),
        ]
    )


def cmd_verify_ci() -> None:
    cmd_fmt_check()
    cmd_gen_index(check=True)
    cmd_lint()
    cmd_typecheck()
    cmd_test()
    cmd_pre_commit()
    cmd_lint_commit()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Playbook automation.")
    parser.add_argument(
        "command",
        choices=[
            "fmt",
            "fmt-check",
            "lint",
            "handbook-lint",
            "typecheck",
            "test",
            "gen-index",
            "pre-commit",
            "lint-commit",
            "verify-ci",
        ],
    )
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    commands = {
        "fmt": cmd_fmt,
        "fmt-check": cmd_fmt_check,
        "lint": cmd_lint,
        "handbook-lint": cmd_handbook_lint,
        "typecheck": cmd_typecheck,
        "test": cmd_test,
        "pre-commit": cmd_pre_commit,
        "lint-commit": cmd_lint_commit,
        "verify-ci": cmd_verify_ci,
    }
    if args.command == "gen-index":
        cmd_gen_index(check=args.check)
        return 0
    commands[args.command]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
