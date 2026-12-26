<!-- @path[rule/design/content-logic-separation.rule.md] -->
<!-- separating independent content and copy from program control logic -->

BOUNDARY
- separate content from program control logic if the content has independent semantics, an independent change cycle, or an independent maintainer
- connect separated content and control logic through a small, explicit interface
- keep program control logic focused on structure, state transitions, and contracts rather than prose wording

COPY
- keep long text and explicit interaction copy outside source code rather than embedding them as program variables
- avoid making program logic parse, branch on, or over-reason about natural-language copy
- pass structured identifiers or typed payloads across interfaces when control flow depends on state

MAINTENANCE
- store externalized content in a format suited to its author and review lifecycle
- verify interface contracts between content and logic without coupling tests to incidental wording changes

---
