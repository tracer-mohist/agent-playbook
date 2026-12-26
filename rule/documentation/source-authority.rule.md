<!-- @path[rule/documentation/source-authority.rule.md] -->
<!-- authoritative documentation boundaries, generation, and collaboration records -->

AUTHORITY
- treat the repository as the authoritative record of current project state and executable truth
- maintain one authoritative location for each project fact and avoid duplicated copies
- separate current product facts, development procedures, collaboration history, temporary handoffs, and runtime events

USER DOCS
- generate user documentation from authoritative sources such as code, comments, types, configs, examples, and release metadata whenever feasible
- reserve manual authoring for tutorials, concepts, and usage scenarios that cannot be derived from source definitions
- validate generated documentation in the build or release pipeline and never let it become an independent source of product facts

DEVELOPER DOCS
- keep developer documentation in the repository only when it describes stable architecture, technical constraints, procedures, version-coupled facts, or code-reviewed requirements
- point readers to `make help` instead of duplicating Makefile target lists in `README.md` or `AGENTS.md`

COLLABORATION
- keep observations, proposals, design discussions, unresolved questions, and task lifecycles in GitHub Issues and Pull Requests
- never create parallel repository Notes, Proposals, Decision Logs, or Architecture Decision Records to duplicate platform history
- treat an agent-recorded observation or proposal as non-normative until resolved through collaboration

TRANSFER
- transfer lasting decisions from resolved Issues or Pull Requests into the appropriate authoritative source and link back when useful
- never copy raw discussion transcripts into permanent repository documentation

---
