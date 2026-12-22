"""Markdown structure checks."""

from __future__ import annotations

from playbook.catalog import Messages
from playbook.diagnostics import Diagnostic
from playbook.frontmatter import parse_frontmatter


def count_lines(text: str) -> int:
    if not text:
        return 0
    count = text.count("\n")
    if not text.endswith("\n"):
        count += 1
    return count


def check_markdown(path: str, text: str, messages: Messages) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    diagnostics.extend(_check_eof(path, text, messages))
    diagnostics.extend(_check_lines(path, text, messages))
    return diagnostics


def _check_eof(path: str, text: str, messages: Messages) -> list[Diagnostic]:
    if not text or not text.endswith("\n"):
        return [
            Diagnostic(
                path,
                count_lines(text) or 1,
                "MD-EOF",
                messages.render("MD-EOF", detail=messages.render("MD-EOF-MISSING")),
                "error",
            )
        ]
    if text.endswith("\n\n"):
        return [
            Diagnostic(
                path,
                count_lines(text),
                "MD-EOF",
                messages.render("MD-EOF", detail=messages.render("MD-EOF-EXTRA")),
                "error",
            )
        ]
    return []


def _check_lines(path: str, text: str, messages: Messages) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    in_fence = False
    in_frontmatter = parse_frontmatter(text) is not None
    h1_count = 0
    saw_frontmatter_open = False
    for line_no, raw in enumerate(text.splitlines(), start=1):
        line = raw[:-1] if raw.endswith("\r") else raw
        if line_no == 1 and line == "---":
            saw_frontmatter_open = True
        if line.endswith((" ", "\t")):
            diagnostics.append(
                Diagnostic(
                    path, line_no, "MD-TRAIL", messages.render("MD-TRAIL"), "error"
                )
            )
        if line.startswith("```"):
            in_fence = not in_fence
        if (
            not in_fence
            and not (in_frontmatter and saw_frontmatter_open)
            and line.startswith("# ")
        ):
            h1_count += 1
        if in_frontmatter and line_no > 1 and line == "---":
            in_frontmatter = False
            saw_frontmatter_open = False
    if h1_count != 1:
        diagnostics.append(
            Diagnostic(
                path,
                1,
                "MD-H1",
                messages.render("MD-H1", count=h1_count),
                "error",
            )
        )
    return diagnostics
