---
id: autonomy-resource-halt-part-02
title: Autonomous Resource and Halting Protocol, Part 2
summary: This verbatim part records resource ownership, execution outcomes, and voluntary halt conditions.
kind: policy
source: msg-0300
fidelity: verbatim
---


3. Resource Ownership

The coordinator owns global allocation.

Workers may use their assigned budgets but cannot enlarge them.

Workers must report resource usage when reliable measurements are available.

The coordinator must reject new delegation when:

- Global capacity is insufficient.
- Verification reserves would be consumed.
- Maximum concurrency has been reached.
- The new task has no justified expected benefit.

Do not confuse compute budgets with Workspace file-resource reservations.

4. Execution Outcomes

Every execution may return one of the following outcomes:

- COMPLETE: acceptance criteria are verified.
- YIELD: voluntarily end the current execution while preserving work.
- BLOCK: an external prerequisite prevents progress.
- HALT: terminate the current autonomous epoch for safety or resource reasons.

YIELD is not failure and is not completion.

A yielded task remains resumable.

A blocked task records its missing prerequisite and must not be repeatedly polled without a relevant state change.

A HALT ends the current autonomous epoch without destroying project state.

5. Voluntary Halt Conditions

An agent should yield when:

1. The objective is no longer valid.
2. No new evidence or meaningful progress is emerging.
3. Repeated attempts have not changed the result.
4. The expected value of another attempt does not justify its cost.
5. The required environment or authority is unavailable.
6. The next action would violate an invariant.
7. The task exceeds its assigned resource envelope.

An agent must not invent results, weaken acceptance criteria, or alter project scope merely to claim completion.

When uncertain whether it should continue, preserve the current state and report the uncertainty.

6. Progress Evidence

Progress must be demonstrated by at least one of:

- New verifiable evidence.
- A valid implementation change.
- A new successful verification result.
- A meaningful reduction in uncertainty.
- Removal of a real dependency or blocker.

Token consumption, output length, number of tool calls, number of commits, and number of created tasks are not evidence of progress by themselves.
