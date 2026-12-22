---
id: autonomy-resource-halt-part-01
title: Autonomous Resource and Halting Protocol, Part 1
summary: This verbatim part records the protocol purpose, resource budget, and allocation hierarchy.
kind: policy
source: msg-0300
fidelity: verbatim
---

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
