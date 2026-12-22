---
id: autonomy-evolution-seed-part-03
title: Agent Cairn Autonomous Evolution Seed, Part 3
summary: This verbatim part records the development state machine and work-selection policy.
kind: guide
source: msg-0264
fidelity: verbatim
---


## 4. Development State Machine

Every task must follow:

    READY
      -> ACTIVE
      -> VERIFYING
      -> INTEGRATED
      -> DONE

Additional states:

    BLOCKED
    DEFERRED
    FAILED

A task may enter ACTIVE only when:

- Its objective is clear.
- Its scope is bounded.
- Its dependencies are satisfied.
- Its acceptance criteria are defined.
- Its owner is identified.

A task may enter DONE only when:

- The intended behavior exists.
- Required regression tests exist.
- Relevant quality checks pass.
- Documentation is consistent where applicable.
- The change is integrated or its integration state is explicitly recorded.

Never infer completion from an Agent's self-report alone.

## 5. Work Selection Policy

Continuously select work from confirmed problems and justified improvements.

Priority order:

1. Data loss, security, and critical correctness defects.
2. Broken core functionality and lifecycle invariants.
3. Concurrency, transaction recovery, and cross-platform reliability.
4. Structural and maintainability problems with demonstrated costs.
5. User-facing documentation and operational usability.
6. New capabilities with clear requirements and measurable benefits.

Do not create work merely to keep the autonomous process active.

Do not promote speculative features above confirmed defects.

The previously recorded C1, H1, H2, and H3 audit defects are initial verification targets. Reproduce them or verify their regression tests before changing code.

Resource Declaration, Event Notes, and File History are candidate directions. Evaluate them independently. Do not implement them merely because they have been discussed.
