---
id: collaboration-github-model
title: GitHub Collaboration Model
summary: This policy defines durable Issue, Pull Request, Commit, template, and versioning responsibilities for repository collaboration.
kind: policy
source: msg-1555
fidelity: adapted
---

Keep requirements, implementation work, and development history distinct. An Issue is a proposition: an objective engineering problem, requirement, or maintenance condition. A Pull Request is a change unit: a bounded, coherent, complete, and independently reviewable engineering change. A Commit is an atomic change: an individual logical modification within development history.

These abstractions serve different responsibilities and must not be conflated. An Issue establishes what should hold. A Pull Request organizes and delivers the change required to establish it. A Commit records the logical steps taken during that change. Verification provides evidence that the expected conditions have been satisfied.

Use three general-purpose Issue templates. Feature states an expected capability or behavior. Bug states an observable deviation between actual and expected behavior. Maintenance states project-level maintenance requirements, including refactoring, code style, tooling, infrastructure, configuration, and development processes.

Issues must establish objective and verifiable engineering propositions. Preserve the distinction between observations, expectations, assumptions, unknowns, and interpretations. Keep implementation proposals and subjective recommendations outside the normative Issue description. An Issue defines the problem space and preserves freedom in the solution space. Do not prematurely constrain subsequent human or agent investigation.

Use one general-purpose Pull Request template. Treat a Pull Request as a complete engineering change unit at the review and integration level, not as an individual commit or a mandatory one-Issue-per-PR correspondence. A Pull Request may contain multiple logically coherent commits. An Issue may require multiple Pull Requests. A Pull Request may address multiple related Issues when their scope and acceptance conditions justify the grouping.

Support decomposition of large changes into independently reviewable Pull Requests, with explicit dependencies where required. Keep objectives, scope, implementation, actual modifications, and verification distinct.

Keep collaboration responsibilities consistent across Issue creation and classification, Issue discussion and requirement clarification, Pull Request creation and decomposition, Commit organization and history, Pull Request dependencies and review, verification and CI, merge and change integration, labels, milestones, and other GitHub-native metadata, and versioning and release management.

Keep responsibilities at their appropriate abstraction levels. Use GitHub-native capabilities where they adequately express the required relationships and lifecycle. Avoid redundant metadata, parallel tracking systems, and unnecessary procedural requirements. Collaboration rules must remain applicable to both human contributors and autonomous coding agents.

Preserve the distinction between engineering change classification and version impact. Feature, Bug, and Maintenance describe the nature of an Issue. They do not directly determine the resulting version increment. Relate actual delivered changes, compatibility impact, release decisions, and Semantic Versioning consistently.

The repository should keep three semantically distinct Issue templates, one unified Pull Request template, clear responsibility boundaries for Issue, Pull Request, and Commit, consistent collaboration conventions, and explicit traceability between requirements, changes, commits, and verification. The model must remain internally consistent, concise, objectively interpretable, and suitable for long-term human and agent collaboration.
