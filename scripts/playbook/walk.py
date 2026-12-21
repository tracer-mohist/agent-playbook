"""Walk a repository tree with shared skip rules."""

from __future__ import annotations

from pathlib import Path

from playbook.catalog import Catalog


def should_skip(name: str, catalog: Catalog) -> bool:
    if name in catalog.skip_dirs:
        return True
    hidden_unreserved = name.startswith(".") and name not in catalog.reserved
    return catalog.skip_hidden and hidden_unreserved


def iter_children(directory: Path, catalog: Catalog) -> list[Path]:
    children: list[Path] = []
    for child in directory.iterdir():
        if should_skip(child.name, catalog):
            continue
        children.append(child)
    return sorted(children, key=lambda item: item.name)


def walk_dirs(root: Path, catalog: Catalog) -> list[Path]:
    found = [root]
    for child in iter_children(root, catalog):
        if child.is_dir():
            found.extend(walk_dirs(child, catalog))
    return found


def walk_files(root: Path, catalog: Catalog) -> list[Path]:
    found: list[Path] = []
    for child in iter_children(root, catalog):
        if child.is_dir():
            found.extend(walk_files(child, catalog))
        elif child.is_file():
            found.append(child)
    return found


def relative_posix(root: Path, path: Path) -> str:
    if path == root:
        return "."
    return path.relative_to(root).as_posix()
