"""Structured lint diagnostics."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Diagnostic:
    path: str
    line: int
    rule: str
    message: str
    severity: str

    def format(self) -> str:
        return f"{self.path}:{self.line}: [{self.rule}] {self.message}"


def error_count(items: list[Diagnostic]) -> int:
    return sum(1 for item in items if item.severity == "error")
