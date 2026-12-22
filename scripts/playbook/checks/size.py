"""Line-cap checks for handbook documents and scripts."""

from __future__ import annotations

from playbook.catalog import Catalog, Messages
from playbook.diagnostics import Diagnostic
from playbook.frontmatter import body_after_frontmatter


def count_lines(text: str) -> int:
    if not text:
        return 0
    count = text.count("\n")
    if not text.endswith("\n"):
        count += 1
    return count


def handbook_content(text: str) -> str:
    body = body_after_frontmatter(text)
    if body.startswith("\n"):
        return body[1:]
    return body


def handbook_depth(relative: str, handbook_dir: str) -> int:
    parts = relative.split("/")
    if not parts or parts[0] != handbook_dir:
        return 0
    return max(len(parts) - 2, 0)


def content_line_cap(depth: int, catalog: Catalog) -> int:
    if depth <= 1:
        return catalog.content_line_cap_depth_1
    if depth == 2:
        return catalog.content_line_cap_depth_2
    return catalog.content_line_cap_depth_3


def check_size(path: str, text: str, cap: int, messages: Messages) -> list[Diagnostic]:
    return _over_cap(path, count_lines(text), cap, messages)


def check_handbook_size(
    path: str,
    text: str,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    cap = content_line_cap(handbook_depth(path, catalog.handbook_dir), catalog)
    return _over_cap(path, count_lines(handbook_content(text)), cap, messages)


def _over_cap(
    path: str,
    count: int,
    cap: int,
    messages: Messages,
) -> list[Diagnostic]:
    if count <= cap:
        return []
    return [
        Diagnostic(
            path,
            1,
            "LINE-CAP",
            messages.render("LINE-CAP", count=count, cap=cap),
            "error",
        )
    ]
