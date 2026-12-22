---
id: autonomy-resource-halt-part-01
title: Autonomous Resource and Halting Protocol, Part 1
summary: This verbatim part records resource budgets, ownership, execution outcomes, and voluntary halt conditions.
kind: policy
source: msg-0300
fidelity: verbatim
---

# Autonomous Resource and Halting Protocol, Part 1

AUTONOMOUS RESOURCE AND HALTING PROTOCOL

1. Purpose

Ensure that autonomous agents and agent groups operate within explicit resource limits and can voluntarily stop without being forced to manufacture completion.

The system must preserve project integrity even when:

- Resources are exhausted.
- Work stops progressing.
- Dependencies become unavailable.
- Agents disagree.
- Execution is interrupted.
- Verification cannot be completed.
- No justified work remains.

Autonomy does not imply unlimited execution.

2. Resource Budget

Every autonomous execution epoch must have an explicit budget envelope.

The envelope may include:

- Input and output tokens.
- Financial cost.
- Tool calls.
- External API requests.
- Wall-clock duration.
- Maximum concurrent workers.
- Per-task execution allowance.
- Retry allowance.

Distinguish hard limits from estimated limits.

Hard limits must be enforced by the Agent runtime or orchestrator, not merely by prompt instructions.

When provider usage data is unavailable, record the limitation and use conservative alternative limits.

Budget Hierarchy

Use three allocation levels:

1. Global budget: entire autonomous epoch.
2. Task budget: an accepted task.
3. Agent budget: an individual execution worker.

A child allocation must never exceed the remaining parent budget.

The coordinator must reserve sufficient resources for verification, integration, and recovery.

No automatic budget renewal.

A new epoch requires a new externally authorized budget allocation.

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
