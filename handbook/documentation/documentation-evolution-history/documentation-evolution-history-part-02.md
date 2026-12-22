---
id: documentation-evolution-history-part-02
title: Project Documentation and Evolution History, Part 2
summary: This verbatim part records how decisions and project state stay distinct from collaboration history.
kind: guide
source: msg-0201
fidelity: verbatim
---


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
