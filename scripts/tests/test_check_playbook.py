# @path[scripts/tests/test_check_playbook.py]
"""Boundary tests for scripts/check_playbook.py."""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from check_playbook import check_repo


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _rule_text(rel: str, item_count: int = 1, extra_body: str = "") -> str:
    items = "\n".join(f"- item {i}" for i in range(item_count))
    body = (
        f"SCOPE\n{items}\n{extra_body}\n---\n"
        if extra_body
        else f"SCOPE\n{items}\n\n---\n"
    )
    return f"<!-- @path[{rel}] -->\n<!-- summary -->\n\n{body}"


def _exp_text(rel: str) -> str:
    return f"<!-- @path[{rel}] -->\n<!-- summary -->\n\nSTEP.\n- did thing\n\nNOTE.\n- learned thing\n\n---\n"


def _minimal_repo(tmp_path: Path) -> Path:
    _write(tmp_path, "AGENTS.md", _rule_text("AGENTS.md"))
    _write(tmp_path, "rule/core/sample.rule.md", _rule_text("rule/core/sample.rule.md"))
    _write(
        tmp_path,
        "experience/playbook/sample.exp.md",
        _exp_text("experience/playbook/sample.exp.md"),
    )
    _write(
        tmp_path,
        "reference/values/source.md",
        "# Verbatim Source\n\n" + ("line\n" * 200),
    )
    return tmp_path


def test_minimal_valid_repo_passes_and_exempts_reference(tmp_path: Path) -> None:
    result = check_repo(_minimal_repo(tmp_path))
    assert result.errors == []
    assert result.warnings == []


def test_depth_tiered_line_caps_exclude_header_comments(tmp_path: Path) -> None:
    repo = _minimal_repo(tmp_path)
    _write(
        repo,
        "rule/core/at-cap.rule.md",
        _rule_text("rule/core/at-cap.rule.md", item_count=61),
    )
    assert check_repo(repo).errors == []

    _write(
        repo,
        "rule/core/at-cap.rule.md",
        _rule_text("rule/core/at-cap.rule.md", item_count=62),
    )
    assert any("exceeds depth-2 cap 64" in err for err in check_repo(repo).errors)

    _write(
        repo,
        "rule/core/at-cap.rule.md",
        _rule_text("rule/core/at-cap.rule.md", item_count=1),
    )
    _write(
        repo,
        "rule/core/sub/deep.rule.md",
        _rule_text("rule/core/sub/deep.rule.md", item_count=30),
    )
    assert any("exceeds depth-3 cap 32" in err for err in check_repo(repo).errors)


def test_forbids_part_slicing_and_markdown_headings(tmp_path: Path) -> None:
    repo = _minimal_repo(tmp_path)
    _write(
        repo,
        "rule/core/foo-part-01.rule.md",
        _rule_text("rule/core/foo-part-01.rule.md"),
    )
    _write(
        repo,
        "rule/core/bad-heading.rule.md",
        "<!-- @path[rule/core/bad-heading.rule.md] -->\n<!-- summary -->\n\n# Bad Heading\n- item\n\n---\n",
    )
    errors = check_repo(repo).errors
    assert any("-part-NN" in err for err in errors)
    assert any("headings are forbidden" in err for err in errors)


def test_broken_reference_pointer_fails(tmp_path: Path) -> None:
    repo = _minimal_repo(tmp_path)
    _write(
        repo,
        "rule/core/ref.rule.md",
        "<!-- @path[rule/core/ref.rule.md] -->\n<!-- summary -->\n\nREF\n- see <reference/missing/file.md>\n\n---\n",
    )
    errors = check_repo(repo).errors
    assert any("broken reference pointer" in err for err in errors)


def test_fanout_over_seven_emits_warning_not_error(tmp_path: Path) -> None:
    repo = _minimal_repo(tmp_path)
    for idx in range(8):
        rel = f"rule/core/item-{idx}.rule.md"
        _write(repo, rel, _rule_text(rel))
    result = check_repo(repo)
    assert result.errors == []
    assert any("review signal > 7" in warn for warn in result.warnings)


def test_enforces_single_blank_lines_and_no_trailing_periods(tmp_path: Path) -> None:
    repo = _minimal_repo(tmp_path)
    _write(
        repo,
        "rule/core/no-blank-before-footer.rule.md",
        "<!-- @path[rule/core/no-blank-before-footer.rule.md] -->\n<!-- summary -->\n\nSCOPE\n- valid item\n---\n",
    )
    _write(
        repo,
        "rule/core/double-blank.rule.md",
        "<!-- @path[rule/core/double-blank.rule.md] -->\n<!-- summary -->\n\nSCOPE\n- valid item\n\n\nOTHER\n- second item\n\n---\n",
    )
    _write(
        repo,
        "rule/core/trailing-period.rule.md",
        "<!-- @path[rule/core/trailing-period.rule.md] -->\n<!-- summary -->\n\nSCOPE\n- item with period.\n\n---\n",
    )
    errors = check_repo(repo).errors
    assert any("one blank line" in err for err in errors)
    assert any("unexpected blank line" in err for err in errors)
    assert any("omit trailing period" in err for err in errors)
