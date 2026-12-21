# Agent Governance

This file is the global governance document for the agent-playbook repository.

## Language and writing

- Write every repository document in English.
- Use complete sentences and stable technical terms.
- Prefer lists over markdown tables in governance documents.
- State conclusions first, then supporting conditions and evidence.
- Keep one authoritative location for each maintained fact.

## Directory rules

- Keep repository state in Git. Keep proposals, reviews, and change history in Issues and Pull Requests.
- Do not add parallel decision logs, proposal archives, or hand-maintained file histories.
- Create a handbook domain directory only when a real document belongs there.
- Keep generated files generated. Do not hand-edit `INDEX.md`.
- Put concrete automation in `scripts/`. Keep the root `Makefile`, GitHub workflows, and future git hooks as orchestration layers.

## Orchestration and scripts

The root `Makefile` exposes thin targets such as `fmt`, `fmt-check`, `lint`, `test`, `gen-index`, and `verify-ci`. Each target delegates to `scripts/playbook.py` or another script. Workflows and hooks must call those targets or the scripts directly. They must not embed inline multi-step command logic.

Separating orchestration from concrete script implementations keeps local development, git hooks, and GitHub Actions CI idempotent and debuggable.

## Collaboration model

- An Issue defines a proposition in the problem space.
- A Pull Request delivers one independently reviewable change unit.
- A Commit records one atomic logical change.
- Issue text stays in the problem space and does not prescribe an implementation.

## Quality gates

`make verify-ci` is the blocking gate. It checks script formatting, handbook indexes, document lint, script lint, and unit tests. GitHub Actions runs the same gate on every pull request and on every push to `main`.

Do not weaken a failing gate to claim success.

## Handbook fidelity

Readers and agents must be able to tell whether a handbook document is an exact primary original or adapted content. `handbook/AGENTS.md` defines the required frontmatter fields, including `fidelity`.
