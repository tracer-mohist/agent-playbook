"""Line-cap checks for handbook documents and scripts."""

from __future__ import annotations

from playbook.catalog import Messages
from playbook.checks.markdown import count_lines
from playbook.diagnostics import Diagnostic


def check_size(path: str, text: str, cap: int, messages: Messages) -> list[Diagnostic]:
    count = count_lines(text)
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
