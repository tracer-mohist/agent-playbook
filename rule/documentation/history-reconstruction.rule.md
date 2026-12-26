<!-- @path[rule/documentation/history-reconstruction.rule.md] -->
<!-- file-centric history reconstruction, relationship semantics, and read-only tooling -->

MODEL
- reconstruct project evolution from existing Git commits and collaboration platform records instead of manually maintaining per-file history logs
- use a single file path as the primary query entry point to trace creation, edits, renames, deletions, ancestry, Pull Requests, and Issues
- collect both outgoing and incoming references across Issues and Pull Requests so historical links are not missed

RELATIONSHIPS
- preserve distinct relationship types for temporal order, commit ancestry, textual reference, dependency, association, and causality
- retain source system, record, field, and identifier evidence on every discovered edge
- never infer causality from timestamps or textual mentions alone
- preserve cycles in collaboration reference graphs and guard traversal with visited-node tracking and explicit depth limits

TOOLING
- keep history reconstruction utilities read-only, stateless, and free of independent history databases or manual indexes
- allow Git history collection to work even when collaboration platform access is unavailable
- report missing, unverified, or inaccessible platform capabilities explicitly instead of assuming unverified APIs or inventing facts

REFERENCE
- conceptual background in <reference/documentation/evolution-history-essay.md>
- implementation specification in <reference/documentation/file-history-spec.md>

---
