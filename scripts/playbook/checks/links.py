"""Relative markdown link checks."""

from __future__ import annotations

import re
from pathlib import Path

from playbook.catalog import Messages
from playbook.diagnostics import Diagnostic

LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_links(
    root: Path,
    file_path: Path,
    text: str,
    messages: Messages,
) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    relative = file_path.relative_to(root).as_posix()
    for line_no, line in enumerate(text.splitlines(), start=1):
        for match in LINK.finditer(line):
            diagnostic = _check_target(
                root,
                file_path,
                relative,
                line_no,
                match.group(1),
                messages,
            )
            if diagnostic is not None:
                diagnostics.append(diagnostic)
    return diagnostics


def _check_target(
    root: Path,
    file_path: Path,
    relative: str,
    line_no: int,
    raw_target: str,
    messages: Messages,
) -> Diagnostic | None:
    target = raw_target.split(" ", 1)[0]
    if not target or target.startswith(("#", "http://", "https://", "mailto:")):
        return None
    target = target.split("#", 1)[0]
    if not target:
        return None
    resolved = (file_path.parent / target).resolve()
    try:
        resolved.relative_to(root.resolve())
    except ValueError:
        return Diagnostic(
            relative,
            line_no,
            "LINK-BROKEN",
            messages.render("LINK-BROKEN", target=raw_target),
            "error",
        )
    if resolved.exists():
        return None
    return Diagnostic(
        relative,
        line_no,
        "LINK-BROKEN",
        messages.render("LINK-BROKEN", target=raw_target),
        "error",
    )
