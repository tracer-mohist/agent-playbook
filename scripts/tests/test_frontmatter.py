"""Frontmatter parser boundary checks."""

from __future__ import annotations

from repo_factory import handbook_doc

from playbook.frontmatter import parse_frontmatter


def test_parse_frontmatter_reads_required_fields() -> None:
    parsed = parse_frontmatter(
        handbook_doc(
            "documentation-policy",
            "Project Documentation Policy",
            kind="policy",
            source="msg-0190",
            fidelity="verbatim",
        )
    )
    assert parsed is not None
    assert parsed.fields["id"] == "documentation-policy"
    assert parsed.fields["fidelity"] == "verbatim"


def test_parse_frontmatter_rejects_unclosed_block() -> None:
    text = "---\nid: documentation-policy\n# Title\n"
    assert parse_frontmatter(text) is None
