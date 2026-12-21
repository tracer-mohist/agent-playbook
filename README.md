# Agent Playbook

This repository is a reusable English engineering handbook for agents that maintain GitHub repositories. It stores stable guidance, authoring rules, and the automation that keeps those documents consistent.

## How other repositories reference this playbook

A consuming repository should point agents at this playbook by URL:

`https://github.com/tracer-mohist/agent-playbook`

Agents should read `AGENTS.md`, `INDEX.md`, and `handbook/INDEX.md` from this repository. They should not copy handbook text into local files. A consuming repository keeps a local `AGENTS.md` only for rules that differ from this playbook.

## Local checks

Install Zig 0.17.1 and Ruff 0.17.8, then run the blocking local gate:

```
make install-tools
make verify-ci
```

Useful targets:

- `make gen-index` regenerates `INDEX.md` files.
- `make fmt` formats Zig and Python automation.
- `make fmt-check` checks formatting without writing files.
- `make lint` runs the handbook linter and script lint.
- `make test` runs Zig and Python unit tests.
- `make verify-ci` runs the same checks as GitHub Actions.

The root `Makefile` and GitHub Actions workflows are orchestration layers only. Concrete implementations live in `scripts/`. Separating orchestration from script implementations keeps local development, git hooks, and GitHub Actions CI idempotent and debuggable.

## Proposed handbook taxonomy

Handbook documents will later live in cohesive domain directories. This scaffold does not create empty domain directories.

- `values/` holds cultural values and operating stance.
- `documentation/` holds rules for where project knowledge lives and how history is reconstructed.
- `communication/` holds rules for expressing facts, inferences, proposals, and uncertainty.
- `collaboration/` holds Issue, Pull Request, and Commit responsibilities.
- `quality/` holds lint, verification, and maintainability constraints.
- `autonomy/` holds agent work selection, budgets, halt conditions, and project viability.

`handbook/AGENTS.md` defines the authoring schema, fidelity rules, and lexical naming specification.
