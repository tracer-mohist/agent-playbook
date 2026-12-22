---
id: collaboration-change-management
title: Change Management Model
summary: This model separates Issue propositions, Pull Request change units, Commit steps, and verification evidence.
kind: policy
source: msg-1522
fidelity: verbatim
---

# CHANGE MANAGEMENT MODEL

## ISSUE

An Issue defines an engineering proposition.

It specifies an objective problem, requirement, or maintenance condition, together with its expected state and verifiable acceptance criteria.

An Issue defines the problem space independently of implementation decisions.

Keep observations, expectations, assumptions, and interpretations distinguishable. Preserve the solution space for subsequent investigation and implementation.

## PULL REQUEST

A Pull Request defines a bounded and independently reviewable engineering change unit.

It specifies a complete change objective, its scope, implementation plan, actual modifications, and verification evidence.

A Pull Request represents a complete unit of work at the integration and review level. It may contain multiple commits and does not need to resolve an entire Issue.

Large changes may be decomposed into multiple Pull Requests. Each Pull Request must have a coherent scope and an independently reviewable completion condition. Dependencies between Pull Requests express their integration relationships.

## COMMIT

A Commit records an atomic logical change within the development history.

It represents an individual step in the evolution of a change unit.

A Commit should maintain logical coherence and provide an understandable record of the modification it introduces.

A Pull Request may contain one or more commits. Commit boundaries and Pull Request boundaries serve different purposes and must remain independent.

## RELATIONSHIP

Issue defines the proposition.

Pull Request organizes and delivers the change.

Commit records the logical steps of that change.

Verification establishes whether the delivered change satisfies the expected conditions.

These concepts define different levels of engineering responsibility and must not be conflated.
