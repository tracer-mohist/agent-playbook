---
id: documentation-evolution-history-part-01
title: Project Documentation and Evolution History, Part 1
summary: This verbatim part records the purpose and documentation classification of the history original.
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
