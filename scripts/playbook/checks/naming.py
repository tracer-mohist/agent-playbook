"""Lexical naming checks."""

from __future__ import annotations

import re
from pathlib import Path

from playbook.catalog import Catalog, Messages
from playbook.diagnostics import Diagnostic
from playbook.walk import relative_posix

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SNAKE = re.compile(r"^[a-z_][a-z0-9_]*$")


def is_kebab(name: str) -> bool:
    return KEBAB.fullmatch(name) is not None


def is_snake(name: str) -> bool:
    return SNAKE.fullmatch(name) is not None


def is_reserved(name: str, catalog: Catalog) -> bool:
    return name in catalog.reserved


def handbook_id_ok(doc_id: str, catalog: Catalog) -> bool:
    if is_part_id(doc_id, catalog):
        return True
    if not is_kebab(doc_id):
        return False
    return any(
        doc_id == domain or doc_id.startswith(f"{domain}-")
        for domain in catalog.domains
    )


def is_part_id(doc_id: str, catalog: Catalog) -> bool:
    marker = catalog.part_marker
    if marker not in doc_id:
        return False
    prefix, number = doc_id.rsplit(marker, 1)
    if len(number) != catalog.part_digits or not number.isdigit():
        return False
    return handbook_id_ok(prefix, catalog) and marker not in prefix


def check_path(
    root: Path,
    path: Path,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    relative = relative_posix(root, path)
    if relative.startswith(".github/") or relative == ".github":
        return []
    diagnostics: list[Diagnostic] = []
    for part in path.relative_to(root).parts:
        if is_reserved(part, catalog):
            continue
        if not _segment_ok(relative, part, catalog):
            diagnostics.append(
                Diagnostic(
                    relative,
                    1,
                    "NAME-LEXICAL",
                    messages.render("NAME-LEXICAL"),
                    "error",
                )
            )
            return diagnostics
    diagnostics.extend(_handbook_id_checks(root, path, catalog, messages))
    return diagnostics


def _segment_ok(relative: str, part: str, catalog: Catalog) -> bool:
    stem = Path(part).stem
    suffix = Path(part).suffix
    under_scripts = relative == catalog.scripts_dir or relative.startswith(
        f"{catalog.scripts_dir}/"
    )
    if under_scripts:
        if suffix == catalog.python_suffix:
            return is_snake(stem)
        if suffix:
            return is_kebab(stem) or is_snake(stem)
        return is_snake(part) or is_kebab(part)
    if suffix:
        return is_kebab(stem)
    return is_kebab(part)


def _handbook_id_checks(
    root: Path,
    path: Path,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    relative = relative_posix(root, path)
    prefix = f"{catalog.handbook_dir}/"
    if not relative.startswith(prefix) or path.suffix != catalog.markdown_suffix:
        return []
    if is_reserved(path.name, catalog):
        return []
    diagnostics: list[Diagnostic] = []
    stem = path.stem
    if not handbook_id_ok(stem, catalog):
        diagnostics.append(
            Diagnostic(
                relative, 1, "NAME-LEXICAL", messages.render("NAME-LEXICAL"), "error"
            )
        )
    parts = path.relative_to(root / catalog.handbook_dir).parts
    if len(parts) >= 2 and parts[0] in catalog.domains:
        domain = parts[0]
        if stem != domain and not stem.startswith(f"{domain}-"):
            diagnostics.append(
                Diagnostic(
                    relative,
                    1,
                    "NAME-DOMAIN",
                    messages.render("NAME-DOMAIN"),
                    "error",
                )
            )
    return diagnostics
