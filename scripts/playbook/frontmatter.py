"""Parse handbook frontmatter."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Frontmatter:
    fields: dict[str, str]


def parse_frontmatter(text: str) -> Frontmatter | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return Frontmatter(fields)


def body_after_frontmatter(text: str) -> str:
    if parse_frontmatter(text) is None:
        return text
    end = text.find("\n---\n", 4)
    return text[end + 5 :]
