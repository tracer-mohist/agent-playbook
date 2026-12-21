"""Fixture-driven handbook lint tests."""

from __future__ import annotations

import shutil
from pathlib import Path

from playbook.diagnostics import Diagnostic
from playbook.index_gen import write_indexes
from playbook.lint import lint_tree


def rule_codes(diagnostics: list[Diagnostic]) -> set[str]:
    return {item.rule for item in diagnostics}


def add_valid_docs(root: Path, fixtures: Path) -> None:
    documentation = root / "handbook" / "documentation"
    communication = root / "handbook" / "communication"
    documentation.mkdir(parents=True)
    communication.mkdir(parents=True)
    shutil.copy(
        fixtures / "valid" / "documentation-policy.md",
        documentation / "documentation-policy.md",
    )
    shutil.copy(
        fixtures / "valid" / "communication-integrity.md",
        communication / "communication-integrity.md",
    )


def test_valid_docs_pass(base_repo: Path, fixtures: Path) -> None:
    add_valid_docs(base_repo, fixtures)
    write_indexes(base_repo)
    diagnostics = lint_tree(base_repo)
    assert not [item for item in diagnostics if item.severity == "error"]


def test_oversized_file_fails(base_repo: Path, fixtures: Path) -> None:
    documentation = base_repo / "handbook" / "documentation"
    documentation.mkdir(parents=True)
    shutil.copy(
        fixtures / "invalid" / "oversized.md",
        documentation / "documentation-policy.md",
    )
    write_indexes(base_repo)
    assert "LINE-CAP" in rule_codes(lint_tree(base_repo))


def test_missing_frontmatter_fails(base_repo: Path, fixtures: Path) -> None:
    documentation = base_repo / "handbook" / "documentation"
    documentation.mkdir(parents=True)
    shutil.copy(
        fixtures / "invalid" / "missing-frontmatter.md",
        documentation / "documentation-policy.md",
    )
    write_indexes(base_repo)
    assert "FM-MISSING" in rule_codes(lint_tree(base_repo))


def test_broken_link_fails(base_repo: Path, fixtures: Path) -> None:
    shutil.copy(fixtures / "invalid" / "broken-link-readme.md", base_repo / "README.md")
    write_indexes(base_repo)
    assert "LINK-BROKEN" in rule_codes(lint_tree(base_repo))


def test_stale_index_fails(base_repo: Path, fixtures: Path) -> None:
    add_valid_docs(base_repo, fixtures)
    write_indexes(base_repo)
    shutil.copy(
        fixtures / "invalid" / "stale-index.md",
        base_repo / "handbook" / "INDEX.md",
    )
    assert "INDEX-SYNC" in rule_codes(lint_tree(base_repo))


def test_fanout_threshold_fails(base_repo: Path, fixtures: Path) -> None:
    domain = base_repo / "handbook" / "quality"
    domain.mkdir(parents=True)
    template = (fixtures / "invalid" / "quality-item.md").read_text(encoding="utf-8")
    for index in range(9):
        doc_id = f"quality-item-{index:02d}"
        text = template.replace("quality-item", doc_id).replace(
            "Quality Item",
            f"Quality Item {index:02d}",
        )
        (domain / f"{doc_id}.md").write_text(text, encoding="utf-8")
    write_indexes(base_repo)
    assert "FANOUT-ERROR" in rule_codes(lint_tree(base_repo))


def test_lexical_naming_violation_fails(base_repo: Path, fixtures: Path) -> None:
    documentation = base_repo / "handbook" / "documentation"
    documentation.mkdir(parents=True)
    shutil.copy(
        fixtures / "valid" / "documentation-policy.md",
        documentation / "Documentation_Policy.md",
    )
    write_indexes(base_repo)
    assert "NAME-LEXICAL" in rule_codes(lint_tree(base_repo))


def test_missing_fidelity_fails(base_repo: Path, fixtures: Path) -> None:
    documentation = base_repo / "handbook" / "documentation"
    documentation.mkdir(parents=True)
    shutil.copy(
        fixtures / "invalid" / "missing-fidelity.md",
        documentation / "documentation-policy.md",
    )
    write_indexes(base_repo)
    assert "FM-FIDELITY" in rule_codes(lint_tree(base_repo))


def test_invalid_fidelity_fails(base_repo: Path, fixtures: Path) -> None:
    documentation = base_repo / "handbook" / "documentation"
    documentation.mkdir(parents=True)
    shutil.copy(
        fixtures / "invalid" / "invalid-fidelity.md",
        documentation / "documentation-policy.md",
    )
    write_indexes(base_repo)
    assert "FM-FIDELITY" in rule_codes(lint_tree(base_repo))
