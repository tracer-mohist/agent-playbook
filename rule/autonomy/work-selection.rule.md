<!-- @path[rule/autonomy/work-selection.rule.md] -->
<!-- priority order, task construction, and bounded multi-agent delegation -->

PRIORITY
- fix data loss, security, and critical correctness defects first
- repair broken core functionality and lifecycle invariants second
- address concurrency, recovery, and cross-platform reliability third
- resolve structural and maintainability problems with demonstrated cost fourth
- improve user-facing documentation and operational usability fifth
- build new capabilities with clear requirements and measurable benefit sixth
- never invent work merely to stay active or promote speculative features over confirmed defects

TASK
- define objective, evidence, scope, non-goals, dependencies, ownership, acceptance criteria, and verification for every task
- keep one independently verifiable problem per task and avoid bundling unrelated edits
- never perform broad refactoring as a side effect of a narrow bug fix
- record out-of-scope discoveries separately on the collaboration platform only when justified

DELEGATION
- keep one coordinator responsible for public contracts, shared architecture, integration, conflict resolution, and final acceptance
- bound parallel workers to avoid concurrent writes to shared files or public interfaces
- give each worker an explicit objective, file ownership boundary, dependencies, non-goals, acceptance criteria, and required tests
- inspect every worker's actual implementation and verification output before accepting it
- reassign or handle a failed worker task explicitly so no failed task disappears silently

REFERENCE
- full autonomous seed context in <reference/agent-cairn/autonomous-evolution-seed.md>

---
