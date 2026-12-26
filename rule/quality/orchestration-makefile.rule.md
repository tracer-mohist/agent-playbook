<!-- @path[rule/quality/orchestration-makefile.rule.md] -->
<!-- self-documenting Makefile orchestration and thin script delegation -->

ORCHESTRATION
- keep `Makefile` as a thin, declarative command entry point for common build, check, and release workflows
- place concrete automation logic in versioned scripts under `scripts/` rather than embedding complex shell logic in `Makefile`
- expose one authoritative verification target that runs the same checks locally and in Continuous Integration (CI)

SELF DOCUMENTATION
- generate `make help` output directly from inline comments on `Makefile` targets
- keep the extraction mechanism simple without tying repositories to one fixed parser implementation
- point `README.md` and `AGENTS.md` to `make help` instead of duplicating target lists or descriptions

---
