---
id: collaboration-github-model
title: GitHub Collaboration Model
summary: This model defines GitHub Issue, Pull Request, Commit, template, and versioning responsibilities for collaboration.
kind: policy
source: msg-1555
fidelity: verbatim
---

# GITHUB COLLABORATION MODEL

## PURPOSE

Review and revise the repository's GitHub collaboration model.

Establish a coherent engineering change management model covering Issues, Pull Requests, Commits, and their relationships.

Treat this as a conceptual and structural revision, not merely a template-writing task.

Preserve the distinction between requirements, implementation work, and development history.

## CONCEPTUAL MODEL

Maintain three distinct engineering abstractions:

- Issue: Proposition. Defines an objective engineering problem, requirement, or maintenance condition.
- Pull Request: Change Unit. Defines a bounded, coherent, complete, and independently reviewable engineering change.
- Commit: Atomic Change. Records an individual logical modification within development history.

These abstractions serve different responsibilities and must not be conflated.

An Issue establishes what should hold.

A Pull Request organizes and delivers the change required to establish it.

A Commit records the logical steps taken during that change.

Verification provides evidence that the expected conditions have been satisfied.

## ISSUE MODEL

Provide exactly three general-purpose Issue templates:

- Feature: Expected capability or behavior.
- Bug: Observable deviation between actual and expected behavior.
- Maintenance: Project-level maintenance requirements, including refactoring, code style, tooling, infrastructure, configuration, and development processes.

Issues must establish objective and verifiable engineering propositions.

Preserve the distinction between observations, expectations, assumptions, unknowns, and interpretations.

Keep implementation proposals and subjective recommendations outside the normative Issue description.

An Issue defines the problem space and preserves freedom in the solution space. Do not prematurely constrain subsequent human or agent investigation.

## PULL REQUEST MODEL

Provide exactly one general-purpose Pull Request template.

Treat a Pull Request as a complete engineering change unit at the review and integration level, not as an individual commit or a mandatory one-Issue-per-PR correspondence.

A Pull Request may contain multiple logically coherent commits.

An Issue may require multiple Pull Requests. A Pull Request may address multiple related Issues when their scope and acceptance conditions justify the grouping.

Support decomposition of large changes into independently reviewable Pull Requests, with explicit dependencies where required.

Establish clear boundaries for objectives, scope, implementation, actual modifications, and verification.

## REPOSITORY COLLABORATION

Review the repository's existing collaboration conventions and identify inconsistencies with the conceptual model.

Establish consistent responsibilities and relationships across:

- Issue creation and classification.
- Issue discussion and requirement clarification.
- Pull Request creation and decomposition.
- Commit organization and history.
- Pull Request dependencies and review.
- Verification and CI.
- Merge and change integration.
- Labels, milestones, and other GitHub-native metadata.
- Versioning and release management.

Keep responsibilities at their appropriate abstraction levels.

Use GitHub-native capabilities where they adequately express the required relationships and lifecycle.

Avoid creating redundant metadata, parallel tracking systems, or unnecessary procedural requirements.

Ensure that collaboration rules remain applicable to both human contributors and autonomous coding agents.

## SEMANTIC VERSIONING

Preserve the distinction between engineering change classification and version impact.

Feature, Bug, and Maintenance describe the nature of an Issue. They do not directly determine the resulting version increment.

Establish a consistent relationship between actual delivered changes, compatibility impact, release decisions, and Semantic Versioning.

## SCOPE OF REVISION

Inspect the existing repository before making changes.

Review existing GitHub templates, repository instructions, contribution guidelines, development documentation, automation, and release conventions where relevant.

Identify duplicated, conflicting, ambiguous, or incorrectly assigned responsibilities.

Revise the relevant artifacts as one coherent collaboration model.

Keep the scope focused on collaboration semantics and their practical expression. Do not introduce an unrelated workflow redesign or unnecessary infrastructure.

## EXPECTED RESULT

The repository should have:

- Three semantically distinct Issue templates.
- One unified Pull Request template.
- Clear conceptual definitions and responsibility boundaries for Issue, Pull Request, and Commit.
- Consistent collaboration conventions across relevant repository documentation and GitHub configuration.
- Explicit traceability between requirements, changes, commits, and verification.
- A maintainable model that supports human and agent collaboration.

The final result must be internally consistent, concise, objectively interpretable, and suitable for long-term maintenance.

Validate the resulting templates, documentation, and GitHub configuration against the intended collaboration model.
