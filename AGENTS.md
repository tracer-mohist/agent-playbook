<!-- @path[AGENTS.md] -->
<!-- reading map and constitution for agent-playbook -->

PURPOSE
- define the layout, reading order, and category boundaries for this handbook
- govern reusable engineering rules for agents maintaining GitHub repositories
- serve as the entry point without replacing domain rule files

LAYOUT
- keep normative rules in `rule/` under domain directories
- keep episodic precedent and distillation records in `experience/`
- keep verbatim read-only source documents in `reference/`
- name a prose rule `<name>.rule.md`, a grammar `<name>.ebnf`, and an experience `<name>.exp.md`
- keep `AGENTS.md` as the only handbook map at the repository root

READING
- read this map before loading any domain file
- read `rule/core/` before authoring or editing a rule or experience
- read a domain rule in `rule/<domain>/` before acting in that domain
- read `experience/` only when precedent or design rationale matters
- read `reference/` only when tracing a rule back to its verbatim source

RULE
- treat a rule as normative, abstract, and stateless
- use a rule directly for action and validation
- keep one coherent concept per file without mechanical `-part-NN` slicing
- forbid Markdown `#` headings inside `.rule.md` and `.exp.md` files

EXPERIENCE
- treat an experience as episodic, contextual, and stateful
- use `STEP.` and `NOTE.` to record what happened and why
- never treat an experience as a normative override

REFERENCE
- treat `reference/` as a read-only verbatim archive of long originals and external stance
- exempt `reference/` from active rule line limits and rule block syntax
- point from a rule to its source with `<reference/...>` rather than duplicating prose

BUDGET
- enforce depth-tiered content-line caps excluding leading HTML comment headers
- keep depth 1 files such as `AGENTS.md` within 128 content lines
- keep depth 2 files under `rule/<domain>/` or `experience/<domain>/` within 64 content lines
- keep depth 3 or deeper files within 32 content lines
- treat directory counts of 5, 7, and 9 as review signals rather than forced trim targets

CONFLICT
- let a rule win when a rule conflicts with an experience or a reference
- let a closer domain or local repository rule refine a general rule without breaking higher constraints
- escalate a genuine conflict to a human instead of inventing a third rule

DOMAINS
- `rule/core/` for rule authoring, document structure, writing style, and file grammars
- `rule/autonomy/` for execution cycles, work selection, resource budgets, and voluntary halting
- `rule/collaboration/` for Issue, Pull Request, Commit boundaries, and GitHub workflows
- `rule/communication/` for technical expression, repository language, and epistemic integrity
- `rule/design/` for content-logic separation, Macro abstraction, and directory structure
- `rule/documentation/` for authoritative sources and project history reconstruction
- `rule/quality/` for code constraints, fragile-boundary test design, and Makefile orchestration
- `experience/playbook/` for source distillation and architecture decisions
- `reference/` for verbatim source texts and operating values

---
