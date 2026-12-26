<!-- @path[rule/autonomy/voluntary-halt.rule.md] -->
<!-- execution outcomes, voluntary yield, stagnation, quiescence, and work preservation -->

OUTCOMES
- classify every execution outcome as `[COMPLETE]`, `[YIELD]`, `[BLOCK]`, or `[HALT]`
- treat `[YIELD]` as a resumable voluntary stop rather than failure or completion
- record the missing prerequisite on `[BLOCK]` and avoid repeated polling without a relevant state change
- use `[HALT]` to end an autonomous epoch safely without damaging repository state

YIELD
- yield when the objective is invalid, no new evidence or progress emerges, repeated attempts repeat the same result, cost outweighs expected value, required authority or environment is missing, the next step breaks an invariant, or the task exceeds its budget
- never fabricate results, weaken acceptance criteria, or alter scope to claim completion
- preserve state and report uncertainty if continuing is unjustified

STAGNATION
- reassess after two consecutive checkpoints without substantive progress
- change approach after two substantially identical failed attempts
- transition repeated no-evidence failures to `[YIELD]` or `[BLOCK]` instead of unlimited worker replacement

GROUP HALT
- halt the epoch if global budget is exhausted, repository integrity is uncertain, a critical invariant is violated, verification cannot run safely, repeated integration failures destabilize state, or all remaining work lacks authority or justification
- treat a quiescent state with healthy gates and no justified pending work as a valid terminal state rather than failure

PRESERVATION
- preserve user changes before `[YIELD]`, `[BLOCK]`, or `[HALT]`
- record the active task, baseline revision, verified progress, failed attempts, unresolved uncertainty, remaining budget when measurable, and explicit resume conditions
- forbid any agent from raising global budgets, weakening mandatory gates, changing project mission, or authorizing destructive operations

REFERENCE
- full protocol in <reference/autonomy/resource-halting-protocol.md>

---
