"""Load policy catalogs, message templates, and index templates."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _table(data: dict[str, object], key: str) -> dict[str, object]:
    value = data[key]
    if not isinstance(value, dict):
        raise TypeError(key)
    return value


def _str(data: dict[str, object], key: str) -> str:
    value = data[key]
    if not isinstance(value, str):
        raise TypeError(key)
    return value


def _int(data: dict[str, object], key: str) -> int:
    value = data[key]
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(key)
    return value


def _bool(data: dict[str, object], key: str) -> bool:
    value = data[key]
    if not isinstance(value, bool):
        raise TypeError(key)
    return value


def _str_list(data: dict[str, object], key: str) -> tuple[str, ...]:
    value = data[key]
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise TypeError(key)
    return tuple(value)


def load_toml(path: Path) -> dict[str, object]:
    with path.open("rb") as handle:
        return tomllib.load(handle)


@dataclass(frozen=True)
class Catalog:
    content_line_cap_depth_1: int
    content_line_cap_depth_2: int
    content_line_cap_depth_3: int
    script_line_cap: int
    fanout_warn: int
    fanout_error: int
    root_fanout_error: int
    collection_fanout_warn: int
    collection_fanout_error: int
    reserved: tuple[str, ...]
    skip_dirs: tuple[str, ...]
    skip_hidden: bool
    python_suffix: str
    markdown_suffix: str
    kinds: tuple[str, ...]
    fidelity: tuple[str, ...]
    domains: tuple[str, ...]
    required_fields: tuple[str, ...]
    primary_sources: tuple[str, ...]
    adapted_local_source: str
    part_marker: str
    part_digits: int
    handbook_dir: str
    scripts_dir: str
    index_name: str


@dataclass(frozen=True)
class Messages:
    templates: dict[str, str]

    def render(self, rule: str, **fields: object) -> str:
        template = self.templates[rule]
        return template.format(**fields)


@dataclass(frozen=True)
class IndexTemplates:
    notice: str
    root_heading: str
    handbook_heading: str
    nested_heading: str
    file_entry: str
    dir_index_entry: str
    dir_plain_entry: str
    labels: dict[str, str]


def load_catalog(root: Path | None = None) -> Catalog:
    base = root or repo_root()
    data = load_toml(base / "scripts" / "rules" / "handbook.toml")
    limits = _table(data, "limits")
    names = _table(data, "names")
    handbook = _table(data, "handbook")
    paths = _table(data, "paths")
    return Catalog(
        content_line_cap_depth_1=_int(limits, "content_line_cap_depth_1"),
        content_line_cap_depth_2=_int(limits, "content_line_cap_depth_2"),
        content_line_cap_depth_3=_int(limits, "content_line_cap_depth_3"),
        script_line_cap=_int(limits, "script_line_cap"),
        fanout_warn=_int(limits, "fanout_warn"),
        fanout_error=_int(limits, "fanout_error"),
        root_fanout_error=_int(limits, "root_fanout_error"),
        collection_fanout_warn=_int(limits, "collection_fanout_warn"),
        collection_fanout_error=_int(limits, "collection_fanout_error"),
        reserved=_str_list(names, "reserved"),
        skip_dirs=_str_list(names, "skip_dirs"),
        skip_hidden=_bool(names, "skip_hidden"),
        python_suffix=_str(names, "python_suffix"),
        markdown_suffix=_str(names, "markdown_suffix"),
        kinds=_str_list(handbook, "kinds"),
        fidelity=_str_list(handbook, "fidelity"),
        domains=_str_list(handbook, "domains"),
        required_fields=_str_list(handbook, "required_fields"),
        primary_sources=_str_list(handbook, "primary_sources"),
        adapted_local_source=_str(handbook, "adapted_local_source"),
        part_marker=_str(handbook, "part_marker"),
        part_digits=_int(handbook, "part_digits"),
        handbook_dir=_str(paths, "handbook_dir"),
        scripts_dir=_str(paths, "scripts_dir"),
        index_name=_str(paths, "index_name"),
    )


def load_messages(root: Path | None = None) -> Messages:
    base = root or repo_root()
    data = load_toml(base / "scripts" / "rules" / "messages.toml")
    templates: dict[str, str] = {}
    for key, value in data.items():
        if not isinstance(value, dict):
            raise TypeError(key)
        templates[key] = _str(value, "text")
    return Messages(templates)


def load_index_templates(root: Path | None = None) -> IndexTemplates:
    base = root or repo_root()
    data = load_toml(base / "scripts" / "rules" / "index.toml")
    labels_raw = _table(data, "labels")
    labels = {key: _str(labels_raw, key) for key in labels_raw}
    return IndexTemplates(
        notice=_str(data, "notice"),
        root_heading=_str(data, "root_heading"),
        handbook_heading=_str(data, "handbook_heading"),
        nested_heading=_str(data, "nested_heading"),
        file_entry=_str(data, "file_entry"),
        dir_index_entry=_str(data, "dir_index_entry"),
        dir_plain_entry=_str(data, "dir_plain_entry"),
        labels=labels,
    )
