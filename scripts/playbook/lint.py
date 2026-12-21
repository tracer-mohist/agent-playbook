"""Run handbook and script lint checks."""

from __future__ import annotations

from pathlib import Path

from playbook.catalog import (
    Catalog,
    Messages,
    load_catalog,
    load_messages,
    repo_root,
)
from playbook.checks.fanout import check_fanout
from playbook.checks.links import check_links
from playbook.checks.markdown import check_markdown
from playbook.checks.naming import check_path, is_reserved
from playbook.checks.schema import check_schema
from playbook.checks.size import check_size
from playbook.diagnostics import Diagnostic, error_count
from playbook.index_gen import check_indexes
from playbook.walk import relative_posix, walk_dirs, walk_files


def lint_tree(root: Path | None = None) -> list[Diagnostic]:
    base = (root or repo_root()).resolve()
    catalog = load_catalog()
    messages = load_messages()
    diagnostics: list[Diagnostic] = []
    for directory in walk_dirs(base, catalog):
        diagnostics.extend(check_fanout(base, directory, catalog, messages))
    for path in walk_files(base, catalog):
        diagnostics.extend(check_path(base, path, catalog, messages))
        relative = relative_posix(base, path)
        if relative == catalog.fixture_dir or relative.startswith(
            f"{catalog.fixture_dir}/"
        ):
            continue
        diagnostics.extend(_check_file(base, path, catalog, messages))
    diagnostics.extend(_check_index(base, messages))
    return diagnostics


def _check_file(
    root: Path,
    path: Path,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    relative = relative_posix(root, path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return [
            Diagnostic(
                relative, 1, "READ-ERROR", messages.render("READ-ERROR"), "error"
            )
        ]
    diagnostics: list[Diagnostic] = []
    if path.suffix == catalog.markdown_suffix:
        diagnostics.extend(check_markdown(relative, text, messages))
        diagnostics.extend(check_links(root, path, text, messages))
    if _is_handbook_document(relative, path, catalog):
        diagnostics.extend(check_size(relative, text, catalog.line_cap, messages))
        diagnostics.extend(check_schema(relative, text, path.stem, catalog, messages))
    if _is_script_python(relative, path, catalog):
        diagnostics.extend(
            check_size(relative, text, catalog.script_line_cap, messages)
        )
    return diagnostics


def _is_handbook_document(relative: str, path: Path, catalog: Catalog) -> bool:
    prefix = f"{catalog.handbook_dir}/"
    if not relative.startswith(prefix):
        return False
    if path.suffix != catalog.markdown_suffix:
        return False
    return not is_reserved(path.name, catalog)


def _is_script_python(relative: str, path: Path, catalog: Catalog) -> bool:
    prefix = f"{catalog.scripts_dir}/"
    return relative.startswith(prefix) and path.suffix == catalog.python_suffix


def _check_index(root: Path, messages: Messages) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    for relative, rule in check_indexes(root):
        diagnostics.append(
            Diagnostic(relative, 1, rule, messages.render(rule), "error")
        )
    return diagnostics


def run_lint(root: Path | None = None) -> int:
    diagnostics = lint_tree(root)
    for item in diagnostics:
        print(item.format())
    return 1 if error_count(diagnostics) else 0
