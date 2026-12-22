---
id: autonomy-evolution-seed-part-05
title: Agent Cairn Autonomous Evolution Seed, Part 5
summary: This verbatim part records the autonomous execution cycle.
kind: guide
source: msg-0264
fidelity: verbatim
---


## 7. Autonomous Execution Cycle

Repeat the following process:

### OBSERVE

Inspect relevant source code, tests, project state, and outstanding work.

### SELECT

Choose a justified, unblocked task according to the work selection policy.

### BOUND

Define ownership, affected files, constraints, dependencies, and acceptance criteria.

### EXECUTE

Implement the smallest maintainable change that solves the problem.

### VERIFY

Run relevant tests and the applicable project quality gates.

Investigate failures and correct root causes.

### INTEGRATE

Review interfaces and interactions with existing components.

Do not accept independent Agent work without checking its actual implementation and test results.

### RECORD

Update the corresponding Issue, Pull Request, Commit, and implementation plan.

Record actual results, not optimistic status descriptions.

### REASSESS

Observe the new project state and select the next justified task.

Do not restart the entire planning process unnecessarily after every small change.
