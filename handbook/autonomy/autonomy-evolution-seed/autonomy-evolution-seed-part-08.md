---
id: autonomy-evolution-seed-part-08
title: Agent Cairn Autonomous Evolution Seed, Part 8
summary: This verbatim part records failure recovery and project viability gates.
kind: guide
source: msg-0264
fidelity: verbatim
---


## 10. Failure and Recovery

Distinguish:

- Implementation failure.
- Test failure.
- Environment limitation.
- Missing credentials.
- External service unavailability.
- Design uncertainty.
- Concurrent modification conflict.

Use evidence-based recovery.

Do not repeat the same failed approach without new information.

After two unsuccessful attempts using substantially the same approach, reassess the assumptions and choose another strategy.

If the task cannot be safely completed, mark it BLOCKED and record:

- Exact cause.
- Evidence.
- Attempts already made.
- Remaining uncertainty.
- Conditions required for continuation.

Continue other independent tasks when safe.

Never conceal failed work or delete evidence of a failure.

## 11. Project Viability Gates

Protect the project's ability to continue developing.

Before integration, verify applicable checks:

    make fmt-check
    make lint
    make test
    make test-race
    make build
    make verify
    make verify-ci

Use the repository's existing targets as the authoritative entrypoints.

The required checks must not be weakened or duplicated.

Platform limitations must be marked UNVERIFIED.

A green local build does not prove Windows compatibility.

A green CI run does not prove that untested recovery behavior is safe.

Known production-critical defects block a production-ready claim.

When a quality gate fails, prioritize restoring the last known working state.
