"""Generate and check INDEX.md files from shared templates."""

from __future__ import annotations

from pathlib import Path

from playbook.catalog import (
    Catalog,
    IndexTemplates,
    load_catalog,
    load_index_templates,
    repo_root,
)
from playbook.frontmatter import parse_frontmatter
from playbook.walk import iter_children, should_skip


def needs_index(directory: Path, catalog: Catalog) -> bool:
    if not directory.is_dir():
        return False
    if directory.name == catalog.handbook_dir:
        return True
    return catalog.handbook_dir in directory.parts


def entry_label(path: Path, templates: IndexTemplates) -> str:
    if path.name in templates.labels:
        return templates.labels[path.name]
    if path.suffix == ".md":
        parsed = parse_frontmatter(path.read_text(encoding="utf-8"))
        if parsed is not None and "title" in parsed.fields:
            return parsed.fields["title"]
    return path.name


def render_index(
    directory: Path,
    heading: str,
    catalog: Catalog,
    templates: IndexTemplates,
) -> str:
    lines = [f"# {heading}", "", templates.notice, ""]
    for child in iter_children(directory, catalog):
        if child.name == catalog.index_name:
            continue
        if child.is_dir():
            template = (
                templates.dir_index_entry
                if needs_index(child, catalog)
                else templates.dir_plain_entry
            )
            lines.append(template.format(name=child.name))
            continue
        if child.suffix == catalog.markdown_suffix or child.name in templates.labels:
            lines.append(
                templates.file_entry.format(
                    name=child.name,
                    label=entry_label(child, templates),
                )
            )
    lines.append("")
    return "\n".join(lines)


def index_heading(directory: Path, root: Path, templates: IndexTemplates) -> str:
    if directory == root:
        return templates.root_heading
    if directory.name == "handbook" and directory.parent == root:
        return templates.handbook_heading
    return templates.nested_heading.format(name=directory.name)


def index_targets(root: Path, catalog: Catalog) -> list[Path]:
    targets = [root]
    handbook = root / catalog.handbook_dir
    if not handbook.is_dir():
        return targets
    targets.append(handbook)
    for dirpath in sorted(handbook.rglob("*")):
        if dirpath.is_dir() and not should_skip(dirpath.name, catalog):
            targets.append(dirpath)
    return targets


def generate(
    root: Path | None = None,
    catalog: Catalog | None = None,
    templates: IndexTemplates | None = None,
) -> dict[Path, str]:
    base = root or repo_root()
    loaded_catalog = catalog or load_catalog()
    loaded_templates = templates or load_index_templates()
    generated: dict[Path, str] = {}
    for directory in index_targets(base, loaded_catalog):
        heading = index_heading(directory, base, loaded_templates)
        generated[directory / loaded_catalog.index_name] = render_index(
            directory,
            heading,
            loaded_catalog,
            loaded_templates,
        )
    return generated


def write_indexes(root: Path | None = None) -> None:
    for path, content in generate(root).items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def check_indexes(root: Path | None = None) -> list[tuple[str, str]]:
    base = root or repo_root()
    problems: list[tuple[str, str]] = []
    for path, content in generate(base).items():
        relative = path.relative_to(base).as_posix()
        if not path.is_file():
            problems.append((relative, "INDEX-MISSING"))
            continue
        if path.read_text(encoding="utf-8") != content:
            problems.append((relative, "INDEX-SYNC"))
    return problems
