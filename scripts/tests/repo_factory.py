"""Build temporary handbook test repositories on demand."""

from __future__ import annotations

from pathlib import Path


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    path.write_text(text, encoding="utf-8")


def make_base_repo(root: Path) -> Path:
    write(root / "README.md", "# Fixture\n\nFixture repository.\n")
    write(root / "AGENTS.md", "# Governance\n\nFixture governance.\n")
    write(root / "LICENSE", "MIT\n")
    write(root / "Makefile", "check:\n\ttrue\n")
    write(root / "handbook" / "AGENTS.md", "# Handbook Rules\n\nFixture rules.\n")
    (root / "scripts").mkdir(exist_ok=True)
    return root


def handbook_doc(
    doc_id: str,
    title: str,
    *,
    summary: str = "Fixture handbook document.",
    kind: str = "guide",
    source: str = "handbook",
    fidelity: str | None = "adapted",
    body: str = "Fixture body.",
    include_frontmatter: bool = True,
) -> str:
    lines = [f"# {title}", "", body, ""]
    if not include_frontmatter:
        return "\n".join(lines)
    fields = [
        "---",
        f"id: {doc_id}",
        f"title: {title}",
        f"summary: {summary}",
        f"kind: {kind}",
        f"source: {source}",
    ]
    if fidelity is not None:
        fields.append(f"fidelity: {fidelity}")
    fields.extend(["---", ""])
    return "\n".join(fields + lines)


def write_handbook_doc(root: Path, domain: str, doc_id: str, text: str) -> Path:
    path = root / "handbook" / domain / f"{doc_id}.md"
    write(path, text)
    return path
