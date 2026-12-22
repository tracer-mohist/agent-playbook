# Handbook Authoring Rules

This file defines how handbook documents are named, marked, split, and checked.

## Scope

A handbook document is a markdown file under `handbook/` other than `AGENTS.md` and `INDEX.md`. Governance files keep reserved names and do not use handbook frontmatter.

## Frontmatter schema

Every handbook document starts with YAML frontmatter that contains these fields:

- `id`: the document identifier. It must match the filename stem.
- `title`: the human-readable title.
- `summary`: one sentence that states the document purpose.
- `kind`: `principle`, `guide`, or `policy`.
- `source`: the origin of the body text.
- `fidelity`: `verbatim` or `adapted`.

`kind` describes the role of the document. `principle` is a normative stance. `guide` is an operational procedure. `policy` is a binding rule.

`fidelity` describes origin. Readers and agents must always know whether a document is an exact primary original or adapted content.

## Fidelity rules

- `fidelity: verbatim` means the body is an exact primary original, or a lossless part of one.
- A verbatim document must set `source` to a primary source identifier such as `msg-0190` or `values-and-operating-principles`.
- A verbatim document must not use `source: handbook`.
- `fidelity: adapted` means the body was translated, restructured, summarized, or synthesized.
- An adapted document must set `source` to `handbook` or to one or more primary source identifiers.
- `kind` and `fidelity` are independent. A policy may be verbatim or adapted.

The linter rejects a missing or invalid `fidelity` value and rejects a `source` that violates these bindings.

## Content-line limits and lossless splitting

Count only content lines after the frontmatter block. Depth is the number of directories between `handbook/` and the document.

- Depth 1, `handbook/<domain>/<doc>.md`: at most 128 content lines.
- Depth 2, `handbook/<domain>/<topic>/<doc>.md`: at most 64 content lines.
- Depth 3 or deeper: at most 32 content lines.

Structure and identity come from directory names, filenames, frontmatter, and typography. A handbook document does not need a markdown H1.

When a verbatim original exceeds the limit for its depth, split it at section boundaries into a self-similar collection directory:

- Name the directory with the original document id.
- Write part files named `{id}-part-01.md`, `{id}-part-02.md`, and so on.
- Keep each part within the content-line limit for its depth.
- If a natural section still exceeds that limit, split again into a deeper directory.
- Preserve the original wording and order so the parts reconstruct the source without loss.
- Give the collection an auto-generated `INDEX.md`.

## Lexical naming

All handbook directory names, filenames, and document ids use one parallel pattern:

- Use lowercase kebab-case.
- Use a domain prefix followed by a noun-phrase topic, such as `documentation-policy`.
- Keep the filename stem identical to `id`.
- Keep collection part ids in the form `{id}-part-NN`, with a two-digit part number.
- Keep Python modules in snake_case, such as `index_gen.py` and `cli.py`.

Reserved names are `README.md`, `AGENTS.md`, `INDEX.md`, `LICENSE`, `Makefile`, `pyproject.toml`, `ruff.toml`, `uv.lock`, `.editorconfig`, `.pre-commit-config.yaml`, `.python-version`, and `.gitignore`. GitHub requires the names under `.github/`.

## Proposed taxonomy

Create a domain directory only when a real document belongs there. The proposed domains are:

- `values/` for cultural values and operating stance.
- `documentation/` for document classification, single-source facts, and history reconstruction.
- `communication/` for constructive expression, epistemic status, and message integrity.
- `collaboration/` for Issue, Pull Request, and Commit responsibilities.
- `quality/` for lint, verification, and maintainability constraints.
- `autonomy/` for work selection, budgets, halt conditions, and project viability.

These boundaries follow the source clusters. Documentation sources decide where knowledge lives. Communication sources decide how claims are stated. Collaboration sources decide how work moves from proposition to integrated change. Quality sources decide how artifacts stay reviewable. Autonomy sources decide how agents proceed without continuous direction. Values sources decide the stance behind those procedures.

## Directory fan-out

A typical directory holds about five children. Seven children emit a review warning. Nine children are an error. The repository root uses a higher error threshold because it holds governance and tool configuration. A split-original collection may hold more part files: it warns at 16 children and errors at 24. Hidden files are ignored. Python files under `scripts/` keep a 200-line file cap and follow the same directory fan-out rules.

## Local rules

Add a nested `AGENTS.md` only when local rules differ from this file.
