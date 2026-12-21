"""Directory fan-out checks."""

from __future__ import annotations

from pathlib import Path

from playbook.catalog import Catalog, Messages
from playbook.checks.naming import handbook_id_ok, is_part_id
from playbook.diagnostics import Diagnostic
from playbook.walk import iter_children, relative_posix


def is_collection(directory: Path, catalog: Catalog) -> bool:
    children = iter_children(directory, catalog)
    names = {child.name for child in children}
    if catalog.index_name not in names:
        return False
    if not handbook_id_ok(directory.name, catalog):
        return False
    return any(
        child.suffix == catalog.markdown_suffix
        and is_part_id(child.stem, catalog)
        and child.stem.startswith(directory.name)
        for child in children
    )


def check_fanout(
    root: Path,
    directory: Path,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    children = [
        child
        for child in iter_children(directory, catalog)
        if not child.name.startswith(".")
    ]
    count = len(children)
    collection = is_collection(directory, catalog)
    warn_at = catalog.collection_fanout_warn if collection else catalog.fanout_warn
    if collection:
        error_at = catalog.collection_fanout_error
    elif directory == root:
        error_at = catalog.root_fanout_error
    else:
        error_at = catalog.fanout_error
    path = relative_posix(root, directory)
    if count >= error_at:
        return [
            Diagnostic(
                path,
                1,
                "FANOUT-ERROR",
                messages.render("FANOUT-ERROR", count=count, threshold=error_at),
                "error",
            )
        ]
    if count >= warn_at:
        return [
            Diagnostic(
                path,
                1,
                "FANOUT-WARN",
                messages.render("FANOUT-WARN", count=count, threshold=warn_at),
                "warning",
            )
        ]
    return []
