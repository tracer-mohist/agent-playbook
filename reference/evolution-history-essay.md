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

## 5. RELATIONSHIPS AND CAUSAL ANALYSIS

The reconstructed history should preserve the different meanings of relationships.

At minimum, distinguish:

- Temporal order: when events occurred.
- Ancestry: how commits relate through parent relationships.
- Reference: whether one Issue or PR mentions another.
- Dependency: whether one change requires another.
- Association: whether a commit or PR is related to a particular file or issue.
- Causality: whether available evidence supports the conclusion that one event contributed to another.

These relationships must not be treated as interchangeable.

For example, a PR mentioning an Issue does not necessarily prove that the Issue caused the PR.

The relationship graph should retain edge types and their supporting evidence. Causal conclusions should only be made when the available relationships justify them.

The Git commit graph provides an existing ancestry structure. However, the combined Issue and PR reference graph may contain cycles. The system should preserve these reference relationships rather than arbitrarily forcing the entire graph into a directed acyclic graph.

### 5.1 Logical Time and Formal Causality

A further research direction is to reconstruct event dependencies and logical ordering from the discovered relationships.

Logical clocks may represent the partial ordering of events established by causal dependencies. Events without a known causal relationship should not be assigned an artificial causal ordering merely because their timestamps differ.

Lean may be considered for expressing and verifying the formal rules used to derive causal relationships.

This is a possible direction for formal analysis, not a requirement to introduce Lean into the initial implementation.

## 6. EXPECTED CAPABILITIES

The intended system should provide three principal capabilities.

**File History**

Given a file path, retrieve its Commit, PR, and Issue history.

**Relationship Exploration**

Explore relevant historical relationships through references, reverse references, dependencies, branches, and merges.

**Evolution Reconstruction**

Explain the development context of a file, including the changes made, their associated discussions, and the relationships between successive changes.

The system should distinguish known facts from inferred relationships and explicitly preserve missing or uncertain information.

## 7. DESIGN PRINCIPLES

Apply the following principles when evaluating future development work:

1. Do not duplicate information already maintained by Git or the collaboration platform.
2. Do not introduce a separate repository-based system for project decision tracking.
3. Prefer generating user documentation from authoritative project sources.
4. Keep collaboration history in Issues and PRs.
5. Reconstruct project history from existing records rather than requiring manual historical documentation.
6. Preserve the semantic distinction between references, dependencies, chronological order, and causality.
7. Support file-centric queries as the primary entry point for historical investigation.
8. Avoid introducing infrastructure or abstraction that is not justified by a demonstrated requirement.

## 8. EXPECTED UNDERSTANDING

The central idea is not to create more documentation.

It is to reduce the amount of information that must be manually maintained while improving the ability to understand the product and its history.

The repository represents the current project state.

The collaboration platform preserves the development process.

Automated analysis connects existing records and reconstructs the project's evolution.

An agent should be able to start with one file path and progressively discover the changes, Pull Requests, Issues, and historical relationships that explain its development.

The objective is to make project history recoverable from actual development events, rather than dependent on the accuracy and continued maintenance of manually written historical documents.
