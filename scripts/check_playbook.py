# @path[scripts/check_playbook.py]
"""Validate agent-playbook layout, naming, line budgets, block shape, and references."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PART_SLICE = re.compile(r"(?:^|-)part-\d+(?:$|-)")
SCOPE_LABEL = re.compile(r"^[A-Z]+(?: [A-Z]+)*$")
MD_HEADING = re.compile(r"^#{1,6}\s")
MD_TABLE = re.compile(r"^\|.*\|$")
REF_POINTER = re.compile(r"(?<!`)<(reference/[a-zA-Z0-9._/-]+)>")

DEPTH_CAPS = {1: 128, 2: 64}
DEEP_CAP = 32
GRAMMAR_CAP = 128
SOFT_FANOUT_LIMIT = 7


@dataclass
class CheckResult:
    """Collected errors and non-blocking warnings from a playbook check."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    checked_files: int = 0

    def fail(self, rel: str, message: str) -> None:
        self.errors.append(f"fail {rel}: {message}")

    def warn(self, rel: str, message: str) -> None:
        self.warnings.append(f"warn {rel}: {message}")


def depth_cap(depth: int) -> int:
    """Return the content-line cap for a given handbook depth."""
    return DEPTH_CAPS.get(depth, DEEP_CAP)


def _content_lines_md(lines: list[str]) -> int:
    idx = 0
    while (
        idx < len(lines)
        and lines[idx].startswith("<!--")
        and lines[idx].endswith("-->")
    ):
        idx += 1
    while idx < len(lines) and lines[idx] == "":
        idx += 1
    return len(lines) - idx


def _content_lines_ebnf(lines: list[str]) -> int:
    idx = 0
    while (
        idx < len(lines) and lines[idx].startswith("(*") and lines[idx].endswith("*)")
    ):
        idx += 1
    while idx < len(lines) and lines[idx] == "":
        idx += 1
    return len(lines) - idx


def _strip_known_suffix(name: str, suffixes: tuple[str, ...]) -> str | None:
    for suffix in suffixes:
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return None


def _check_header(lines: list[str], rel: str, result: CheckResult) -> bool:
    expected = f"<!-- @path[{rel}] -->"
    if len(lines) < 3:
        result.fail(rel, "file is too short to contain header and body")
        return False
    if lines[0] != expected:
        result.fail(rel, f"line 1 must be `{expected}`")
        return False
    if not (lines[1].startswith("<!--") and lines[1].endswith("-->")):
        result.fail(rel, "line 2 must be a single-line HTML comment summary")
        return False
    if lines[2] != "":
        result.fail(rel, "line 3 must be blank after the header")
        return False
    return True


def _check_no_headings_or_tables(
    lines: list[str], rel: str, result: CheckResult
) -> None:
    for lineno, line in enumerate(lines, start=1):
        if MD_HEADING.match(line):
            result.fail(rel, f"line {lineno}: Markdown `#` headings are forbidden")
        if MD_TABLE.match(line):
            result.fail(rel, f"line {lineno}: Markdown tables are forbidden")


def _read_list_items(
    lines: list[str], idx: int, end: int, rel: str, result: CheckResult
) -> tuple[int, int]:
    items = 0
    while idx < end and lines[idx].startswith("- "):
        if lines[idx].endswith("."):
            result.fail(
                rel, f"line {idx + 1}: omit trailing period on rule or experience items"
            )
        items += 1
        idx += 1
    return idx, items


def _check_rule_body(lines: list[str], rel: str, result: CheckResult) -> None:
    if lines[-1] != "---":
        result.fail(rel, "last line must be `---`")
        return
    idx = 3
    sections = 0
    end = len(lines) - 1
    while idx < end:
        if lines[idx] == "":
            result.fail(
                rel, f"line {idx + 1}: unexpected blank line before section label"
            )
            return
        if not SCOPE_LABEL.match(lines[idx]):
            result.fail(rel, f"line {idx + 1}: expected ALL CAPS section label")
            return
        sections += 1
        idx, items = _read_list_items(lines, idx + 1, end, rel, result)
        if items == 0:
            result.fail(rel, f"line {idx}: section must contain at least one `- ` item")
            return
        if idx >= end or lines[idx] != "":
            result.fail(
                rel,
                f"line {idx + 1}: each section must end with one blank line before the next section or `---`",
            )
            return
        idx += 1
    if sections == 0:
        result.fail(rel, "rule file must define at least one section")


def _check_experience_body(lines: list[str], rel: str, result: CheckResult) -> None:
    if lines[-1] != "---":
        result.fail(rel, "last line must be `---`")
        return
    idx = 3
    end = len(lines) - 1
    labels: list[str] = []
    while idx < end:
        if lines[idx] == "":
            result.fail(
                rel, f"line {idx + 1}: unexpected blank line before experience section"
            )
            return
        label = lines[idx]
        if label not in {"STEP.", "NOTE."}:
            result.fail(
                rel, f"line {idx + 1}: experience section must be `STEP.` or `NOTE.`"
            )
            return
        labels.append(label)
        idx, items = _read_list_items(lines, idx + 1, end, rel, result)
        if items == 0:
            result.fail(
                rel, f"line {idx}: `{label}` must contain at least one `- ` item"
            )
            return
        if idx >= end or lines[idx] != "":
            result.fail(
                rel,
                f"line {idx + 1}: each section must end with one blank line before the next section or `---`",
            )
            return
        idx += 1
    if labels not in (["STEP."], ["STEP.", "NOTE."]):
        result.fail(
            rel, "experience must contain `STEP.` and at most one trailing `NOTE.`"
        )


def _check_ebnf(lines: list[str], rel: str, result: CheckResult) -> None:
    expected = f"(* {rel} *)"
    if not lines or lines[0] != expected:
        result.fail(rel, f"line 1 must be `{expected}`")
    if not any("ebnf subset version: 1" in line for line in lines):
        result.fail(rel, "missing `ebnf subset version: 1` header")
    content_count = _content_lines_ebnf(lines)
    if content_count > GRAMMAR_CAP:
        result.fail(
            rel, f"{content_count} content lines exceeds grammar cap {GRAMMAR_CAP}"
        )


def _check_references(text: str, rel: str, root: Path, result: CheckResult) -> None:
    for match in REF_POINTER.finditer(text):
        target = match.group(1)
        if not (root / target).is_file():
            result.fail(rel, f"broken reference pointer `<{target}>`")


def _check_name(segment: str, rel: str, result: CheckResult) -> None:
    if PART_SLICE.search(segment):
        result.fail(rel, "mechanical `-part-NN` slicing is forbidden")
    if not KEBAB.match(segment):
        result.fail(rel, f"name `{segment}` must be lowercase kebab-case")


def _check_markdown_doc(
    path: Path,
    root: Path,
    depth: int,
    kind: str,
    result: CheckResult,
) -> None:
    rel = path.relative_to(root).as_posix()
    result.checked_files += 1
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if _check_header(lines, rel, result):
        _check_no_headings_or_tables(lines, rel, result)
        if kind == "experience":
            _check_experience_body(lines, rel, result)
        else:
            _check_rule_body(lines, rel, result)
    cap = depth_cap(depth)
    content_count = _content_lines_md(lines)
    if content_count > cap:
        result.fail(
            rel, f"{content_count} content lines exceeds depth-{depth} cap {cap}"
        )
    _check_references(text, rel, root, result)


def _check_directories(base: Path, root: Path, result: CheckResult) -> None:
    dirs = sorted([base, *(p for p in base.rglob("*") if p.is_dir())])
    for directory in dirs:
        rel_dir = directory.relative_to(root).as_posix()
        if directory != base:
            _check_name(directory.name, rel_dir, result)
        entries = sorted(p for p in directory.iterdir() if not p.name.startswith("."))
        if len(entries) > SOFT_FANOUT_LIMIT:
            result.warn(
                rel_dir,
                f"directory has {len(entries)} entries (review signal > {SOFT_FANOUT_LIMIT})",
            )


def _check_tree(
    root: Path,
    top_dir: str,
    allowed_suffixes: tuple[str, ...],
    result: CheckResult,
) -> None:
    base = root / top_dir
    if not base.is_dir():
        result.fail(top_dir, "required top-level directory is missing")
        return
    _check_directories(base, root, result)
    for path in sorted(p for p in base.rglob("*") if p.is_file()):
        rel = path.relative_to(root).as_posix()
        stem = _strip_known_suffix(path.name, allowed_suffixes)
        if stem is None:
            result.fail(rel, f"unexpected file extension under `{top_dir}/`")
            continue
        _check_name(stem, rel, result)
        depth = len(path.relative_to(base).parts)
        if top_dir == "reference":
            result.checked_files += 1
            continue
        if path.name.endswith(".ebnf"):
            result.checked_files += 1
            lines = path.read_text(encoding="utf-8").splitlines()
            _check_ebnf(lines, rel, result)
        else:
            kind = "experience" if top_dir == "experience" else "rule"
            _check_markdown_doc(path, root, depth, kind, result)


def check_repo(root: Path = ROOT) -> CheckResult:
    """Run all playbook structural and content checks on a repository root."""
    result = CheckResult()
    agents_md = root / "AGENTS.md"
    if not agents_md.is_file():
        result.fail("AGENTS.md", "root AGENTS.md is missing")
    else:
        _check_markdown_doc(agents_md, root, depth=1, kind="rule", result=result)

    _check_tree(root, "rule", (".rule.md", ".ebnf"), result)
    _check_tree(root, "experience", (".exp.md",), result)
    _check_tree(root, "reference", (".md",), result)
    return result


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for playbook validation."""
    target = Path(argv[0]).resolve() if argv else ROOT
    result = check_repo(target)
    for warning in result.warnings:
        print(warning, file=sys.stderr)
    for error in result.errors:
        print(error, file=sys.stderr)
    if result.errors:
        print(
            f"playbook check failed: {len(result.errors)} error(s) across {result.checked_files} files",
            file=sys.stderr,
        )
        return 1
    print(f"playbook check passed: {result.checked_files} files checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
