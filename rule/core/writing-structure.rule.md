<!-- @path[rule/core/writing-structure.rule.md] -->
<!-- document structure and block layout for handbook files -->

HEADER
- start every `.rule.md`, `.exp.md`, and `AGENTS.md` file with `<!-- @path[<path>] -->`
- place a single-line HTML comment summary on line 2
- leave one blank line between the header and the first section

BODY
- start each section with an ALL CAPS label on its own line
- forbid Markdown `#` headings in `.rule.md`, `.exp.md`, and `AGENTS.md`
- express rule and experience bodies as single-level dashed lists (`- `)
- keep one topic per section and separate sections with one blank line
- use `STEP.` and optional `NOTE.` as the only section labels in `.exp.md` files
- forbid Markdown tables in handbook rules and experiences

FOOTER
- end every `.rule.md`, `.exp.md`, and `AGENTS.md` file with `---` followed by one newline

PRECEDENCE
- let case govern word shape
- let delimiters and prose govern inline combinations
- let block structure govern document sections
- keep structure independent from inline wording rules

---
