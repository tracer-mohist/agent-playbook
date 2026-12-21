#!/usr/bin/env python3
"""Thin CLI wrapper around handbook generation, lint, and script checks."""

from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

ZIG_VERSION = "0.17.1"
RUFF_VERSION = "0.17.8"
ZIG_ARCHIVES = {
    "x86_64": {
        "url": ("https://ziglang.org/download/0.17.1/zig-x86_64-linux-0.17.1.tar.xz"),
        "sha256": ("3581863e3cbcfd0fce0efc682ce7e9e93da96668a977791d356a26d2a7e9b17a"),
        "dirname": "zig-x86_64-linux-0.17.1",
    },
    "aarch64": {
        "url": ("https://ziglang.org/download/0.17.1/zig-aarch64-linux-0.17.1.tar.xz"),
        "sha256": ("a1546d5646eb184437918d6635ca6b762a0e889eac09cef720ee7a1ed3fe7795"),
        "dirname": "zig-aarch64-linux-0.17.1",
    },
}


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def cache_dir() -> Path:
    path = repo_root() / ".cache"
    path.mkdir(parents=True, exist_ok=True)
    return path


def run(command: list[str], *, cwd: Path | None = None) -> None:
    completed = subprocess.run(command, cwd=cwd or repo_root(), check=False)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def which(name: str) -> str | None:
    return shutil.which(name)


def zig_bin() -> str:
    found = which("zig")
    if found:
        return found
    machine = os.uname().machine
    archive = ZIG_ARCHIVES.get(machine)
    if archive is None:
        raise SystemExit(f"unsupported architecture for Zig: {machine}")
    candidate = Path.home() / ".local" / archive["dirname"] / "zig"
    if candidate.is_file():
        return str(candidate)
    cached = cache_dir() / archive["dirname"] / "zig"
    if cached.is_file():
        return str(cached)
    raise SystemExit(
        "zig is not installed; run python3 scripts/playbook.py install-tools"
    )


def ruff_cmd() -> list[str]:
    found = which("ruff")
    if found:
        return [found]
    local = Path.home() / ".local" / "bin" / "ruff"
    if local.is_file():
        return [str(local)]
    probe = subprocess.run(
        [sys.executable, "-m", "ruff", "--version"],
        check=False,
        capture_output=True,
        text=True,
    )
    if probe.returncode == 0:
        return [sys.executable, "-m", "ruff"]
    raise SystemExit(
        "ruff is not installed; run python3 scripts/playbook.py install-tools"
    )


def lint_bin() -> Path:
    return cache_dir() / "handbook-lint"


def python_files() -> list[str]:
    scripts = repo_root() / "scripts"
    files = [
        str(path.relative_to(repo_root())) for path in sorted(scripts.rglob("*.py"))
    ]
    return files


def install_tools() -> None:
    machine = os.uname().machine
    archive = ZIG_ARCHIVES.get(machine)
    if archive is None:
        raise SystemExit(f"unsupported architecture for Zig: {machine}")
    if which("zig") is None:
        destination = cache_dir() / archive["dirname"]
        if not (destination / "zig").is_file():
            with tempfile.TemporaryDirectory() as tmp:
                tarball = Path(tmp) / "zig.tar.xz"
                urllib.request.urlretrieve(archive["url"], tarball)
                digest = sha256_file(tarball)
                if digest != archive["sha256"]:
                    raise SystemExit("Zig archive checksum mismatch")
                with tarfile.open(tarball, "r:xz") as tar:
                    tar.extractall(cache_dir())
        os.environ["PATH"] = f"{destination}:{os.environ.get('PATH', '')}"
    pip_command = [sys.executable, "-m", "pip", "install", f"ruff=={RUFF_VERSION}"]
    completed = subprocess.run(pip_command, cwd=repo_root(), check=False)
    if completed.returncode != 0:
        run([*pip_command, "--break-system-packages"])


def sha256_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def build_linter() -> None:
    zig = zig_bin()
    output = lint_bin()
    source = repo_root() / "scripts" / "handbook-lint.zig"
    if output.is_file() and output.stat().st_mtime >= source.stat().st_mtime:
        return
    run(
        [
            zig,
            "build-exe",
            "scripts/handbook-lint.zig",
            f"-femit-bin={output}",
            "-O",
            "ReleaseSafe",
        ]
    )


def cmd_fmt() -> None:
    run([zig_bin(), "fmt", "scripts/handbook-lint.zig"])
    run([*ruff_cmd(), "format", "--config", "scripts/ruff.toml", *python_files()])


def cmd_fmt_check() -> None:
    run([zig_bin(), "fmt", "--check", "scripts/handbook-lint.zig"])
    run(
        [
            *ruff_cmd(),
            "format",
            "--check",
            "--config",
            "scripts/ruff.toml",
            *python_files(),
        ]
    )


def cmd_lint() -> None:
    build_linter()
    run([str(lint_bin()), str(repo_root())])
    run([*ruff_cmd(), "check", "--config", "scripts/ruff.toml", *python_files()])
    zig = zig_bin()
    completed = subprocess.run(
        [
            zig,
            "build-exe",
            "scripts/handbook-lint.zig",
            "-femit-bin=/tmp/handbook-lint-warn",
        ],
        cwd=repo_root(),
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        sys.stderr.write(completed.stderr)
        raise SystemExit(completed.returncode)
    warning_text = completed.stderr.strip()
    if warning_text:
        sys.stderr.write(warning_text + "\n")
        raise SystemExit("zig build produced warnings")


def cmd_test() -> None:
    run([zig_bin(), "test", "scripts/handbook-lint.zig"])
    run([sys.executable, "scripts/tests/test-handbook.py"])


def cmd_gen_index(check: bool) -> None:
    command = [sys.executable, "scripts/gen-index.py"]
    if check:
        command.append("--check")
    run(command)


def cmd_verify_ci() -> None:
    cmd_fmt_check()
    cmd_gen_index(check=True)
    cmd_lint()
    cmd_test()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Playbook automation wrapper.")
    parser.add_argument(
        "command",
        choices=[
            "install-tools",
            "fmt",
            "fmt-check",
            "lint",
            "test",
            "gen-index",
            "verify-ci",
        ],
    )
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "install-tools":
        install_tools()
    elif args.command == "fmt":
        cmd_fmt()
    elif args.command == "fmt-check":
        cmd_fmt_check()
    elif args.command == "lint":
        cmd_lint()
    elif args.command == "test":
        cmd_test()
    elif args.command == "gen-index":
        cmd_gen_index(check=args.check)
    elif args.command == "verify-ci":
        cmd_verify_ci()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
