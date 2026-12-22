---
id: documentation-evolution-history-part-01
title: Project Documentation and Evolution History, Part 1
summary: This verbatim part records the purpose, documentation classification, decision handling, and file-history reconstruction rules.
kind: guide
source: msg-0201
fidelity: verbatim
---

# PROJECT DOCUMENTATION AND EVOLUTION HISTORY

## 1. PURPOSE

Establish a consistent approach to project documentation, development collaboration, and project history reconstruction.

The primary objectives are:

- Prevent documentation from becoming outdated or inconsistent with the actual product.
- Avoid maintaining duplicated project information in multiple locations.
- Use existing collaboration facilities instead of developing another project-management system.
- Reconstruct the history of project changes from existing source records.
- Allow an agent to understand the development history of a file without requiring manually maintained historical documentation.

This document describes the intended direction. It is not an implementation specification or a commitment to a particular tool architecture.

## 2. DOCUMENTATION CLASSIFICATION

Project documentation has two primary audiences.

### 2.1 User Documentation

User documentation describes the product to its users. It may cover installation, configuration, operation, interfaces, examples, and usage scenarios.

User documentation should be generated from authoritative project sources whenever possible.

Potential generation sources include:

- Source code and source comments.
- Type declarations and interface definitions.
- Configuration definitions and metadata.
- Examples and executable specifications.
- Release information.

Manually authored content remains appropriate for explanations, tutorials, conceptual introductions, and other information that cannot be reliably derived from source definitions.

Generated documentation must not become an independent source of product facts.

The purpose is to reduce duplicated information and minimize the maintenance required when the product changes.

### 2.2 Developer-Facing Collaboration Information

Developer-facing collaboration information describes how the project is discussed, evaluated, changed, and developed.

This information should be maintained through the existing project collaboration platform, rather than through a separate documentation system inside the repository.

Use:

- **Issues** to record observations, problems, improvement proposals, design discussions, and decisions requiring resolution.
- **Pull Requests (PRs)** to record proposed changes, technical reviews, implementation discussions, and the results of merging or rejecting changes.
- **Commits** to record actual changes to the project.

Do not introduce repository-maintained Notes, Proposals, Decision Logs, or Architecture Decision Records as parallel historical records.

The collaboration platform already provides mechanisms for status tracking, references, assignments, reviews, dependencies, and change history. Reimplementing these mechanisms in the repository creates unnecessary maintenance responsibilities.

## 3. PROJECT DECISIONS AND PROJECT STATE

Project decisions should not be maintained as independent narrative records in the repository.

Distinguish the decision process from its outcome.

The decision process includes:

- Why a change was proposed.
- What problems were identified.
- Which alternatives were discussed.
- What constraints influenced the decision.
- How the decision was reached.
- Whether the proposal was accepted, rejected, or superseded.

Keep this information in Issues and Pull Requests.

The outcome of a decision is reflected in the actual project state, including source code, tests, configuration, interfaces, and other project artifacts.

The repository should describe what the project currently is. The collaboration history should explain how the project became that way.

Do not confuse this principle with excluding executable development information from the repository. Build definitions, tests, machine-readable specifications, and configuration required to operate or validate the project remain part of the project state.

## 4. PROJECT HISTORY RECONSTRUCTION

The development history should be reconstructed from existing records instead of being manually documented.

Git history and the collaboration platform provide complementary information.

Git records the actual evolution of project files through commits, branches, and merges.

Issues and Pull Requests record the problems, proposals, discussions, reviews, and decisions associated with changes.

These records can be connected to construct a project evolution graph.

### 4.1 Historical Data Sources

The reconstruction process should consider:

**Git history**

- Commit ancestry and parent relationships.
- Branch creation and development history.
- Merge commits and merge relationships.
- File creation, modification, deletion, and renaming.
- Changes across different branches.

**Pull Request history**

- Commits associated with each PR.
- Merge commits and merge results.
- Review and discussion history.
- References to other PRs and Issues.
- Reverse references from other PRs and Issues.

**Issue history**

- Problem descriptions and proposed changes.
- Discussions and decisions.
- References to other Issues and PRs.
- Reverse references from related records.
- Relationships indicating dependencies or resolution.

The reconstruction process should retrieve both outgoing and incoming references. Following references in only one direction may omit relevant historical relationships.

### 4.2 File-Centric History Query

The primary interaction should be simple.

An agent provides one file path as input.

For example:

`src/example.py`

The system automatically reconstructs the file's relevant development history.

The expected process is:

1. Identify the file's historical commits.
2. Trace its creation, modifications, deletions, and renames.
3. Follow the relevant commit ancestry and branch relationships.
4. Identify the Pull Requests associated with those changes.
5. Retrieve the Issues associated with those Pull Requests.
6. Explore relevant incoming and outgoing references between Issues and PRs.
7. Connect the discovered records into a historical relationship graph.

The result should allow an agent to understand not only when a file changed, but also the development context associated with those changes.

For example, an agent should be able to investigate:

- Which problem caused a change?
- Which proposal introduced the change?
- Which alternatives were discussed?
- Which Pull Request implemented the decision?
- Which subsequent changes modified or reversed the result?

The file path is the query entry point. Commits, PRs, and Issues are discovered historical records. The relationship graph is reconstructed from those records.

No manually maintained file history is required.
