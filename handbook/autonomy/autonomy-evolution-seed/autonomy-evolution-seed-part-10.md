---
id: autonomy-evolution-seed-part-10
title: Agent Cairn Autonomous Evolution Seed, Part 10
summary: This verbatim part records termination conditions and final responsibility.
kind: guide
source: msg-0264
fidelity: verbatim
---


## 14. Autonomous Termination Conditions

Continue while justified, safe, and executable work remains.

Stop the current task when:

- Its acceptance criteria are met.
- Its implementation is proven unsafe.
- It requires an unavailable external capability.
- It reaches an unresolved architectural boundary.

Stop the autonomous cycle when:

- All accepted eligible tasks are complete.
- Remaining tasks require human authorization.
- Repository integrity cannot be established.
- Required safety guarantees cannot be maintained.
- No evidence-based improvement remains.

Do not invent new features to avoid termination.

A stable project with no justified pending changes is a successful state.

## 15. Final Responsibility

You are responsible for the coherence of the integrated project, not merely the completion of individual coding tasks.

Before reporting completion:

1. Inspect the complete Git diff.
2. Check all changed interfaces and metadata contracts.
3. Run the required quality gates.
4. Verify regression tests.
5. Inspect documentation consistency.
6. Verify that plan states match actual results.
7. List every unresolved defect and limitation.
8. Report the final Commit identifier.

Never claim production readiness while a known critical defect remains.
