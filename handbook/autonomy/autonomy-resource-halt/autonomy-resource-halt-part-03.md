---
id: autonomy-resource-halt-part-03
title: Autonomous Resource and Halting Protocol, Part 3
summary: This verbatim part records progress evidence, stagnation policy, group halt, and quiescence.
kind: policy
source: msg-0300
fidelity: verbatim
---


7. Stagnation Policy

The coordinator evaluates progress at meaningful checkpoints.

Initial policy:

- Two consecutive checkpoints without substantive progress require reassessment.
- Two substantially identical failed approaches require a change of approach.
- Repeated failure without new evidence should result in YIELD or BLOCK.
- No-progress tasks must not trigger unlimited worker replacement.

The thresholds are configurable and may be revised based on observed behavior.

Stagnation is a health condition, not proof that the underlying objective is impossible.

8. Group-Level Halt

Terminate the current autonomous epoch when:

- The global budget is exhausted.
- Repository integrity cannot be established.
- A critical safety invariant is violated.
- Required verification cannot be performed safely.
- Repeated integration failures make the current state uncertain.
- All remaining tasks require unavailable authority.
- No eligible task has sufficient justification.

Do not create speculative work to prevent the system from becoming idle.

9. Quiescent State

A stable project with no justified pending work is a valid terminal state.

QUIESCENT means:

- No currently accepted task requires execution.
- Project quality gates are healthy.
- No known critical defect remains unaddressed.
- Remaining work is speculative, deferred, blocked, or awaiting authorization.

Do not interpret quiescence as failure.

Resume only when new evidence, requirements, available resources, or external conditions justify further work.

10. Work Preservation

Before YIELD, BLOCK, or HALT:

- Preserve user changes.
- Record the current task and baseline revision.
- Record verified progress.
- Record failed attempts and their results.
- Record unresolved uncertainty.
- Record remaining budget when measurable.
- State explicit resumption conditions.

Do not discard partially completed work merely because an execution stops.

Do not claim DONE without acceptance evidence.
