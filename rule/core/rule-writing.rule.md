<!-- @path[rule/core/rule-writing.rule.md] -->
<!-- form, placement, and budget for rules and experiences -->

FORM
- name the universe, then state the target set the rule allows
- treat the complement of the target set as forbidden
- mark an unclear target set as `[pending]` and confirm it with a human
- carry one coherent concept per rule file and one item per line
- write imperative sentences in plain english with conditions first
- distinguish `if` from `only if` and use natural relation words instead of arrows or symbols
- expand an abbreviation at its first use

PLACEMENT
- keep general authoring rules in `rule/core/` and domain rules in `rule/<domain>/`
- keep concrete examples, project state, and narrative history out of a rule
- point to verbatim source texts with `<reference/...>` instead of duplicating them
- never split one concept into mechanical `-part-NN` fragments
- let a closer rule win over a general rule when both apply

BUDGET
- keep each section near seven plus or minus two items
- keep depth 1 files within 128 content lines excluding leading comment headers
- keep depth 2 files within 64 content lines excluding leading comment headers
- keep depth 3 or deeper files within 32 content lines excluding leading comment headers
- split a file by coherent sub-concept only when a section grows its own sections
- treat directory entry counts of 5, 7, and 9 as review signals rather than hard trim targets

---
