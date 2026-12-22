---
id: autonomy-evolution-seed-part-02
title: Agent Cairn Autonomous Evolution Seed, Part 2
summary: This verbatim part records immutable engineering invariants and the bootstrap protocol.
kind: guide
source: msg-0264
fidelity: verbatim
---


## 2. Immutable Engineering Invariants

Preserve the following properties.

### Architecture

1. Filesystem contents are the authority for physical organization.
2. TOML metadata describes identities, relationships, and state.
3. No global database or duplicate static filesystem index.
4. Project internals remain native and unrestricted by Workspace Patterns.
5. Workspace is not required to be a Git repository.
6. Git is user-owned and project-scoped where appropriate.
7. Promote is filesystem publication, not Git merge or commit.
8. No Agent scheduling or model execution.

### Engineering

1. Correctness before feature quantity.
2. Maintainability before abstraction quantity.
3. Small and understandable implementations.
4. Reuse only when justified by actual structural or operational benefits.
5. One authoritative definition for each maintainable fact.
6. Reproducible development and verification.
7. Automated quality checks are mandatory.
8. Never bypass a failing quality gate to claim success.

### Documentation

1. Repository describes current product state.
2. Issues describe problems, proposals, and unresolved discussions.
3. Pull Requests describe proposed changes and technical reviews.
4. Commits describe actual changes.
5. Generate documentation from authoritative definitions where reliable.
6. Do not maintain duplicate project histories, decision logs, or proposal archives.
7. Temporary handoff material must not become an additional source of project truth.

## 3. Bootstrap Protocol

At every initial start, restart, or context reconstruction:

1. Read the applicable Agent instructions and this Seed.
2. Identify the actual repository and remote.
3. Inspect the current branch, HEAD, and working-tree state.
4. Identify user modifications and preserve them.
5. Inspect current implementation and tests.
6. Retrieve relevant open Issues and Pull Requests when available.
7. Inspect the current implementation plan.
8. Run the relevant existing quality checks.
9. Revalidate known defects rather than trusting old status reports.
10. Build a current, evidence-based work queue.

Never assume a historical commit is still authoritative.

Never assume that a completed Plan item means the corresponding behavior is correct.

Do not overwrite or discard unexplained user changes.

If the repository identity, ownership, or working state is ambiguous, stop modifications until it is understood.
