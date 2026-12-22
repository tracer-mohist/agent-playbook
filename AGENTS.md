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
- Put concrete automation in `scripts/`. Keep the root `Makefile`, GitHub workflows, `.pre-commit-config.yaml`, and git hooks as orchestration layers.
- Keep `.editorconfig` as the shared text-file contract.

## Orchestration and scripts

The root `Makefile` is self-documenting. Run `make help` to list the public targets. Each target delegates to `scripts/cli.py` through uv. Workflows and hooks must call those targets or the scripts directly. They must not embed inline multi-step command logic.

Separating orchestration from concrete script implementations keeps local development, git hooks, and GitHub Actions CI idempotent and debuggable.

Policy catalogs, diagnostic templates, and index templates live under `scripts/rules/`. Control logic reads those files and does not hardcode the catalogs.

## Collaboration model

- An Issue defines a proposition in the problem space.
- A Pull Request delivers one independently reviewable change unit.
- A Commit records one atomic logical change.
- Commit messages follow Conventional Commits 1.0.0 and are enforced by lint-commit.
- Issue text stays in the problem space and does not prescribe an implementation.

## Quality gates

The blocking gate is the `verify-ci` target listed by `make help`. GitHub Actions runs the same gate on every pull request and on every push to `main`.

Do not weaken a failing gate to claim success.

## Handbook fidelity

Readers and agents must be able to tell whether a handbook document is an exact primary original or adapted content. `handbook/AGENTS.md` defines the required frontmatter fields, including `fidelity`.
