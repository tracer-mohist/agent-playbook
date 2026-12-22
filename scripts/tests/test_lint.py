"""Handbook lint tests for rule-code firing and path invariants."""

from __future__ import annotations

from pathlib import Path

from repo_factory import handbook_doc, write, write_handbook_doc

from playbook.diagnostics import Diagnostic
from playbook.index_gen import write_indexes
from playbook.lint import lint_tree


def rule_codes(diagnostics: list[Diagnostic]) -> set[str]:
    return {item.rule for item in diagnostics}


def add_valid_docs(root: Path) -> None:
    write_handbook_doc(
        root,
        "documentation",
        "documentation-policy",
        handbook_doc(
            "documentation-policy",
            "Project Documentation Policy",
            kind="policy",
            source="msg-0190",
            fidelity="verbatim",
        ),
    )
    write_handbook_doc(
        root,
        "communication",
        "communication-integrity",
        handbook_doc(
            "communication-integrity",
            "Communication Integrity",
            source="msg-0326, msg-0505",
        ),
    )


def test_valid_docs_pass(base_repo: Path) -> None:
    add_valid_docs(base_repo)
    write_indexes(base_repo)
    diagnostics = lint_tree(base_repo)
    assert not [item for item in diagnostics if item.severity == "error"]


def test_oversized_file_fails(base_repo: Path) -> None:
    extra = "\n".join(f"Line {index}." for index in range(130))
    write_handbook_doc(
        base_repo,
        "documentation",
        "documentation-policy",
        handbook_doc(
            "documentation-policy",
            "Project Documentation Policy",
            body=extra,
        ),
    )
    write_indexes(base_repo)
    assert "LINE-CAP" in rule_codes(lint_tree(base_repo))


def test_depth_two_content_cap_fails(base_repo: Path) -> None:
    extra = "\n".join(f"Line {index}." for index in range(65))
    path = (
        base_repo
        / "handbook"
        / "documentation"
        / "documentation-history"
        / "documentation-history-part-01.md"
    )
    write(
        path,
        handbook_doc(
            "documentation-history-part-01",
            "Documentation History, Part 1",
            body=extra,
        ),
    )
    write_indexes(base_repo)
    assert "LINE-CAP" in rule_codes(lint_tree(base_repo))


def test_missing_frontmatter_fails(base_repo: Path) -> None:
    write_handbook_doc(
        base_repo,
        "documentation",
        "documentation-policy",
        handbook_doc(
            "documentation-policy",
            "Project Documentation Policy",
            include_frontmatter=False,
        ),
    )
    write_indexes(base_repo)
    assert "FM-MISSING" in rule_codes(lint_tree(base_repo))


def test_broken_link_fails(base_repo: Path) -> None:
    write(base_repo / "README.md", "# Fixture\n\nSee [missing](handbook/missing.md).\n")
    write_indexes(base_repo)
    assert "LINK-BROKEN" in rule_codes(lint_tree(base_repo))


def test_index_sync_detects_missing_entry(base_repo: Path) -> None:
    add_valid_docs(base_repo)
    write_indexes(base_repo)
    index = base_repo / "handbook" / "INDEX.md"
    kept = [
        line
        for line in index.read_text(encoding="utf-8").splitlines()
        if "documentation/" not in line
    ]
    write(index, "\n".join(kept) + "\n")
    assert "INDEX-SYNC" in rule_codes(lint_tree(base_repo))


def test_fanout_threshold_fails(base_repo: Path) -> None:
    for index in range(9):
        doc_id = f"quality-item-{index:02d}"
        write_handbook_doc(
            base_repo,
            "quality",
            doc_id,
            handbook_doc(doc_id, f"Quality Item {index:02d}"),
        )
    write_indexes(base_repo)
    assert "FANOUT-ERROR" in rule_codes(lint_tree(base_repo))


def test_lexical_naming_violation_fails(base_repo: Path) -> None:
    path = base_repo / "handbook" / "documentation" / "Documentation_Policy.md"
    write(path, handbook_doc("documentation-policy", "Project Documentation Policy"))
    write_indexes(base_repo)
    assert "NAME-LEXICAL" in rule_codes(lint_tree(base_repo))


def test_missing_fidelity_fails(base_repo: Path) -> None:
    write_handbook_doc(
        base_repo,
        "documentation",
        "documentation-policy",
        handbook_doc(
            "documentation-policy",
            "Project Documentation Policy",
            fidelity=None,
        ),
    )
    write_indexes(base_repo)
    assert "FM-FIDELITY" in rule_codes(lint_tree(base_repo))


def test_invalid_fidelity_fails(base_repo: Path) -> None:
    write_handbook_doc(
        base_repo,
        "documentation",
        "documentation-policy",
        handbook_doc(
            "documentation-policy",
            "Project Documentation Policy",
            fidelity="original",
        ),
    )
    write_indexes(base_repo)
    assert "FM-FIDELITY" in rule_codes(lint_tree(base_repo))
