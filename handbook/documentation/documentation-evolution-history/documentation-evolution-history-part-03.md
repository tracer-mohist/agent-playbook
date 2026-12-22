---
id: documentation-evolution-history-part-03
title: Project Documentation and Evolution History, Part 3
summary: This verbatim part records the historical data sources used to reconstruct file history.
kind: guide
source: msg-0201
fidelity: verbatim
---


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
