# @path[scripts/cli.py]
"""Command line entrypoint for agent-playbook checks and automation."""

from __future__ import annotations

import argparse
import subprocess
import sys

from check_playbook import main as run_playbook_check
from commit_msg import repo_root, write_message_files


def _run(command: list[str]) -> None:
    completed = subprocess.run(command, cwd=repo_root(), check=False)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def cmd_fmt() -> None:
    _run([sys.executable, "-m", "ruff", "format", "scripts"])


def cmd_fmt_check() -> None:
    _run([sys.executable, "-m", "ruff", "format", "--check", "scripts"])


def cmd_playbook_check() -> None:
    code = run_playbook_check([])
    if code != 0:
        raise SystemExit(code)


def cmd_lint() -> None:
    cmd_playbook_check()
    _run([sys.executable, "-m", "ruff", "check", "scripts"])


def cmd_typecheck() -> None:
    _run([sys.executable, "-m", "mypy"])


def cmd_test() -> None:
    _run([sys.executable, "-m", "pytest"])


def cmd_pre_commit() -> None:
    _run([sys.executable, "-m", "pre_commit", "run", "--all-files"])


def cmd_lint_commit() -> None:
    message_paths = write_message_files()
    try:
        for message_path in message_paths:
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
    finally:
        for message_path in message_paths:
            message_path.unlink(missing_ok=True)


def cmd_verify_ci() -> None:
    cmd_fmt_check()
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
            "playbook-check",
            "typecheck",
            "test",
            "pre-commit",
            "lint-commit",
            "verify-ci",
        ],
    )
    args = parser.parse_args(argv)
    commands = {
        "fmt": cmd_fmt,
        "fmt-check": cmd_fmt_check,
        "lint": cmd_lint,
        "playbook-check": cmd_playbook_check,
        "typecheck": cmd_typecheck,
        "test": cmd_test,
        "pre-commit": cmd_pre_commit,
        "lint-commit": cmd_lint_commit,
        "verify-ci": cmd_verify_ci,
    }
    commands[args.command]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
