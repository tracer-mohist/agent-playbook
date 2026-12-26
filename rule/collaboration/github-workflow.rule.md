<!-- @path[rule/collaboration/github-workflow.rule.md] -->
<!-- GitHub templates, platform-native lifecycle, and semantic versioning separation -->

TEMPLATES
- maintain exactly three general-purpose Issue templates for Feature, Bug, and Maintenance
- define Feature as an expected capability or behavior
- define Bug as an observable deviation between actual and expected behavior
- define Maintenance as project-level refactoring, style, tooling, infrastructure, configuration, or process work
- maintain exactly one unified Pull Request template for all changes

LIFECYCLE
- use GitHub-native Issues, Pull Requests, reviews, labels, milestones, references, and Continuous Integration (CI) checks as the collaboration system
- avoid redundant metadata, parallel tracking systems, or unnecessary procedural layers
- keep collaboration rules objective and equally applicable to human contributors and autonomous agents
- preserve explicit traceability across requirements, Pull Requests, Commits, and verification evidence

VERSIONING
- separate Issue classification from Semantic Versioning impact
- determine version increments from actual delivered changes, compatibility impact, and release decisions rather than from Feature, Bug, or Maintenance labels

---
