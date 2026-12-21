"""Handbook frontmatter schema and fidelity checks."""

from __future__ import annotations

from playbook.catalog import Catalog, Messages
from playbook.diagnostics import Diagnostic
from playbook.frontmatter import parse_frontmatter


def check_schema(
    path: str,
    text: str,
    stem: str,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    parsed = parse_frontmatter(text)
    if parsed is None:
        return [
            Diagnostic(path, 1, "FM-MISSING", messages.render("FM-MISSING"), "error")
        ]
    diagnostics: list[Diagnostic] = []
    for field in catalog.required_fields:
        if field not in parsed.fields:
            rule = "FM-FIDELITY" if field == "fidelity" else "FM-FIELD"
            diagnostics.append(
                Diagnostic(
                    path,
                    1,
                    rule,
                    messages.render("FM-FIELD", field=field)
                    if rule == "FM-FIELD"
                    else messages.render(
                        "FM-FIDELITY",
                        allowed=", ".join(catalog.fidelity),
                    ),
                    "error",
                )
            )
    diagnostics.extend(_check_values(path, stem, parsed.fields, catalog, messages))
    return diagnostics


def _check_values(
    path: str,
    stem: str,
    fields: dict[str, str],
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    doc_id = fields.get("id")
    if doc_id is not None and doc_id != stem:
        diagnostics.append(
            Diagnostic(path, 1, "NAME-ID", messages.render("NAME-ID"), "error")
        )
    kind = fields.get("kind")
    if kind is not None and kind not in catalog.kinds:
        diagnostics.append(
            Diagnostic(
                path,
                1,
                "FM-KIND",
                messages.render("FM-KIND", allowed=", ".join(catalog.kinds)),
                "error",
            )
        )
    fidelity = fields.get("fidelity")
    source = fields.get("source")
    if fidelity is not None and fidelity not in catalog.fidelity:
        diagnostics.append(
            Diagnostic(
                path,
                1,
                "FM-FIDELITY",
                messages.render("FM-FIDELITY", allowed=", ".join(catalog.fidelity)),
                "error",
            )
        )
    elif fidelity is not None and source is not None:
        diagnostics.extend(_check_binding(path, fidelity, source, catalog, messages))
    return diagnostics


def _check_binding(
    path: str,
    fidelity: str,
    source: str,
    catalog: Catalog,
    messages: Messages,
) -> list[Diagnostic]:
    if not source:
        detail = messages.render("FM-BIND-EMPTY")
        return [_bind(path, detail, messages)]
    if fidelity == "verbatim" and not _primary_list(source, catalog, False):
        return [_bind(path, messages.render("FM-BIND-VERBATIM"), messages)]
    adapted_unbound = fidelity == "adapted" and source != catalog.adapted_local_source
    if adapted_unbound and not _primary_list(source, catalog, True):
        return [_bind(path, messages.render("FM-BIND-ADAPTED"), messages)]
    return []


def _bind(path: str, detail: str, messages: Messages) -> Diagnostic:
    return Diagnostic(
        path,
        1,
        "FM-BIND",
        messages.render("FM-BIND", detail=detail),
        "error",
    )


def _primary_list(source: str, catalog: Catalog, allow_local: bool) -> bool:
    items = [item.strip() for item in source.split(",")]
    if not items or any(not item for item in items):
        return False
    for item in items:
        if allow_local and item == catalog.adapted_local_source:
            continue
        if item not in catalog.primary_sources:
            return False
    return True
