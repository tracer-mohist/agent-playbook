# Agent Playbook

This repository is a reusable English engineering handbook for agents that maintain GitHub repositories. It separates active rules, episodic experience, and verbatim source archives so agents can load compact normative guidance on demand without losing provenance.

## How to use this handbook

Consuming repositories should reference this playbook by URL:

`https://github.com/tracer-mohist/agent-playbook`

Start with `AGENTS.md` for the reading map, category boundaries, and conflict resolution order. Do not copy handbook rules into consuming repositories; keep a local `AGENTS.md` only for repository-specific deltas.

## Repository layout

- `AGENTS.md` is the root reading map and handbook constitution.
- `rule/` holds active, stateless, normative `.rule.md` rules and `.ebnf` grammars organized by domain.
- `experience/` holds episodic `.exp.md` precedent and distillation records.
- `reference/` holds read-only verbatim originals and external operating values.
- `scripts/` holds the lightweight Python checker, commit-message selector, and boundary tests.

## Local checks

Install `uv`, then run `make help` to list all available targets. The full local and CI gate is `make verify-ci`.
