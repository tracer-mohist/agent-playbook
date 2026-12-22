---
id: documentation-maintenance-boundaries
title: Documentation Maintenance Boundaries
summary: This policy assigns current project state, collaboration history, generated user documentation, and temporary agent records to distinct authorities.
kind: policy
source: msg-0214
fidelity: adapted
---

# Documentation Maintenance Boundaries

A repository is the authority for current project state. Collaboration history lives on the hosting platform. User documentation should be derived from maintained sources. Temporary agent records must not become a second source of project truth.

These boundaries let a new agent recover current state and development history from source records and the collaboration platform, without relying on accumulated handoff documents.

## Authorities

Keep these classes of information distinct:

- Current product facts belong in source code, tests, configuration, interfaces, and stable developer documentation.
- Development procedures belong in repository documentation that stays versioned with the project.
- Development collaboration history belongs in Issues, Pull Requests, and Commits.
- Temporary agent handoff material is operational aid. It is not permanent documentation.
- Workspace runtime event records describe product operation. They are not the project's development history.

Do not treat a runtime event note as a substitute for Git history, Issue discussion, or Pull Request review. Do not treat a handoff note as an established requirement.

## Collaboration records

Use the existing collaboration platform:

- Issues record problems, proposals, design discussions, and unresolved matters.
- Pull Requests record technical review, implementation discussion, and the result of merging or rejecting a change.
- Commits record actual changes to project files.

Do not create repository-maintained Notes, Proposals, Decision Logs, or Architecture Decision Records as parallel historical records.

## Documentation maintenance

Prefer generating user documentation from source code, interface definitions, configuration, tests, and examples. Generated documentation must not become an independent source of product facts.

Do not require a manually maintained history for each file. Reconstruct project history from Git and from Issue and Pull Request records, including forward references, reverse references, and merge relationships.

Do not assume that a collaboration platform supports an unverified query or API. Record unverified platform capabilities as unverified.

## Decision rule

Before adding or keeping a document, classify its purpose:

- If it states a current product or engineering fact, keep it with the authoritative project source.
- If it records discussion, proposal, review, or changing status, keep it on the collaboration platform.
- If it is temporary handoff or runtime event material, keep it out of permanent documentation.

The durable objective is recoverable project state and history. The means is fewer manually maintained copies of information that Git and the collaboration platform already record.
