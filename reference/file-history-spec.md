# File History — Design and Implementation Specification

## 1. Objective

Create a small, read-only historical analysis tool under `scripts/` in the Agent Cairn repository.

The tool is named `file-history`.

Its primary input is a single file path.

It reconstructs the file's development history using existing Git records and project collaboration platform records.

The result is a structured relationship graph and a human-readable report.

The tool must not become an independent project history database or project management system.

## 2. Architecture Principles

Follow these principles:

1. Existing records remain authoritative.
2. Git provides source-code history.
3. The collaboration platform provides Issues, Pull Requests, Reviews, and discussion history.
4. The tool only retrieves, normalizes, relates, and presents existing information.
5. Every relationship must preserve its type and available evidence.
6. References, dependencies, ancestry, temporal order, and causality are distinct.
7. Missing information must be reported, not inferred silently.
8. No persistent history database or manually maintained index.
9. The utility must be read-only.
10. Do not introduce LLM calls, agent scheduling, or background services.

This tool belongs to repository development infrastructure, not to the `agents-workspace` product.

## 3. Implementation Environment

Use Go 1.22+ and the Go standard library.

Entry point:

    scripts/file-history/

Execution:

    go run ./scripts/file-history <PATH>

Requirements:

- No third-party runtime dependency.
- Cross-platform operation.
- Use `os/exec` with argument arrays; do not use shell command construction.
- Use the standard HTTP and JSON libraries.
- Participate in `go test ./...`, `go vet ./...`, and existing project quality gates.
- Do not modify the existing product binary or its runtime behavior.

Suggested source layout:

    scripts/file-history/
        main.go
        git.go
        forge.go
        graph.go
        render.go
        history_test.go

Keep the design small. Split files by stable responsibilities, not by individual functions.

## 4. Functional Pipeline

Implement the following stages:

1. Resolve the Git repository and input file path.
2. Collect the file's Git history.
3. Discover related Pull Requests.
4. Discover related Issues and references.
5. Normalize all records into a common graph model.
6. Preserve relationship evidence and completeness information.
7. Render text or JSON.

The Git collector must work independently when platform access is unavailable.

## 5. Graph Contract

### Nodes

Support:

- file
- commit
- pull_request
- issue

Every node has:

- Stable identifier.
- Entity kind.
- Source identifier.
- Source-specific data.

### Edges

At minimum support:

- modifies
- parent_of
- renames_to
- contains_commit
- references
- depends_on
- closes

Do not treat all edges as generic associations.

### Evidence

Every edge should retain available evidence:

- Source system.
- Source record.
- Source field or relationship.
- Relevant URL or identifier when available.

Temporal information must remain separate from causal relationships.

Do not infer causality from timestamps or textual references alone.

The graph may contain cycles in collaboration references. Traversal must use visited-node tracking and explicit relation-depth limits.

Git ancestry must preserve commit parent relationships, including merges.

## 6. Git Collector

Collect:

- Commit identifiers and parent identifiers.
- Merge relationships.
- File additions, modifications, deletions, and renames.
- Author and committer identities.
- Author and committer timestamps.
- Commit subjects.
- Relevant branches and tags.

Default scope: all locally available references.

Support an explicit current-reference-only mode.

Do not run `git fetch`, change references, switch branches, or alter the working tree.

Use structured Git output. Handle paths containing spaces and non-ASCII characters.

Do not assume `git log --follow` alone provides complete rename and merge history.

Report shallow repositories, unavailable references, and incomplete history.

Do not output full file contents or patches by default.

## 7. Collaboration Platform Adapter

Investigate the actual repository remote and supported collaboration platform before implementation.

Do not assume GitHub-specific APIs.

Determine whether the platform supports:

- Commit-to-PR associations.
- PR commit lists.
- PR discussions and reviews.
- Issue relationships.
- Outgoing references.
- Incoming or reverse references.
- Dependency relationships.
- Pagination and authentication.

Implement only capabilities confirmed by actual documentation or reproducible API tests.

Use a small provider-specific adapter. Do not build a generic plugin framework.

Do not scrape web page HTML as the primary integration method.

Never persist credentials or include tokens in diagnostic output.

If platform access is unavailable, return a Git-only result with an explicit platform status.

Support partial results without discarding successfully retrieved Git history.

## 8. CLI Contract

Primary interface:

    go run ./scripts/file-history <PATH>

Options:

    --json
    --git-only
    --refs all|current
    --relation-depth N

Defaults:

- Text output.
- All locally available references.
- One level of collaboration relationship expansion.
- No persistent cache.
- No repository modifications.

The output should include:

- Queried file.
- Repository identity.
- Git history summary.
- Related Pull Requests.
- Related Issues.
- Typed relationships.
- Sources and completeness.
- Unresolved references and limitations.

JSON must use a stable schema version.

Both output modes must communicate equivalent facts.

## 9. Operational Constraints

The utility must:

- Detect when the input is outside the Git repository.
- Support historical files that no longer exist in the working tree.
- Report files without tracked history.
- Avoid shell injection.
- Avoid logging credentials.
- Avoid modifying Git state.
- Avoid writing generated reports into the repository by default.
- Distinguish no records found from records unavailable.
- Distinguish unsupported provider capabilities from authentication failure.
- Report pagination or result truncation.

No database, daemon, background indexer, or mandatory cache.

## 10. Task Decomposition

### T0 — Architecture and Contract

Owner: coordinator.

Deliver:

- Common node and edge model.
- Evidence model.
- Source completeness model.
- JSON schema.
- CLI contract.
- Repository package layout.
- Acceptance criteria.

Freeze public interfaces before parallel implementation.

### T1 — Git History Collector

Owner: independent worker.

Files:

- `git.go`
- Git collector tests.

Responsibilities:

- Locate repository root.
- Resolve input paths.
- Collect commit history.
- Preserve parent and merge relationships.
- Trace renames.
- Support all local references and current-reference mode.
- Detect incomplete history.

Acceptance:

- File creation and modification.
- File deletion.
- File rename.
- Branch divergence and merge.
- File paths with spaces and Unicode.
- Deleted historical input paths.
- Shallow repository warnings.
- No Git state modifications.

### T2 — Collaboration Platform Capability Research

Owner: independent worker.

Do not modify the shared graph implementation.

Investigate:

- Actual remote provider.
- Official API availability.
- Authentication.
- Commit-to-PR lookup.
- Issue and PR relationships.
- Reverse-reference queries.
- Pagination.
- Rate limits.

Deliver a capability report and reproducible examples.

Explicitly classify each capability as available, unsupported, unverified, or inaccessible.

Do not invent API endpoints.

### T3 — Collaboration Adapter

Owner: worker assigned after T2.

Files:

- `forge.go`
- Provider adapter tests.

Responsibilities:

- Retrieve PR and Issue records.
- Associate PRs with commits.
- Retrieve outgoing and incoming relationships when supported.
- Preserve platform evidence.
- Report incomplete or unavailable data.

No writes to the collaboration platform.

### T4 — Relationship Graph

Owner: coordinator or dedicated worker.

Files:

- `graph.go`
- Graph tests.

Responsibilities:

- Normalize records from Git and the collaboration adapter.
- Deduplicate nodes by stable source identifiers.
- Preserve typed edges.
- Preserve evidence.
- Keep temporal and causal semantics separate.
- Support bounded relationship traversal.
- Handle cycles correctly.

### T5 — CLI and Reporting

Owner: independent worker after contract freeze.

Files:

- `main.go`
- `render.go`
- CLI tests.

Responsibilities:

- Parse command-line arguments.
- Orchestrate data sources.
- Render readable text.
- Render stable JSON.
- Communicate partial results and source limitations.

### T6 — Integration and Documentation

Owner: coordinator.

Responsibilities:

- Integrate independent components.
- Add end-to-end tests.
- Add example sessions.
- Document requirements and platform capabilities.
- Add usage guidance to appropriate developer documentation.
- Verify all existing engineering checks.

Do not create a permanent project-history database or manual history documents.

## 11. Testing

Use synthetic local Git repositories for tests.

Do not depend on live credentials or network services in ordinary tests.

Git tests must cover:

- Add, modify, delete, rename.
- Branch divergence.
- Merge commits.
- Multiple commit parents.
- Unicode paths.
- Shallow history.
- Missing local references.
- No history for input path.

Platform tests must use a fake HTTP transport or equivalent deterministic fixture.

Cover:

- Multiple PRs associated with one commit.
- PRs containing multiple commits.
- Issue references.
- Reverse references.
- Explicit dependencies.
- Graph cycles.
- Pagination.
- Rate limiting.
- Unauthorized responses.
- Unsupported capabilities.

Integration tests must cover:

- Git-only operation.
- Git plus platform operation.
- Partial platform availability.
- Stable JSON output.
- Text output.
- No repository modifications.
- No credentials in logs.

All tests must be deterministic and must not require live platform access.

## 12. Engineering Quality

Use the existing project engineering commands.

Run:

    make fmt
    make lint
    make test
    make verify

Do not add a separate linter or dependency framework.

Historical analysis must not become a mandatory network-dependent CI check.

Its unit and fixture-based tests should participate in the normal Go test suite.

## 13. Non-Goals

Do not implement:

- Project documentation generation as a general framework.
- Issue or PR management.
- Decision log storage.
- Event Note storage.
- Repository mutation.
- Git fetching or branch switching.
- Persistent historical databases.
- LLM-based historical explanations.
- General graph databases.
- Web interfaces.
- Agent orchestration.

## 14. Acceptance Criteria

The first complete version must:

1. Accept a single file path.
2. Locate its Git repository.
3. Reconstruct its available file history.
4. Preserve branch and merge relationships.
5. Trace rename history within documented limitations.
6. Discover associated PRs and Issues when supported.
7. Retrieve reverse references when supported.
8. Preserve typed relationships and evidence.
9. Distinguish facts from inference.
10. Report missing and incomplete data.
11. Produce readable text and stable JSON.
12. Work without collaboration platform credentials.
13. Leave the Git repository unchanged.
14. Pass existing project quality gates.

A Git-only implementation is a useful independent milestone, but it must not be described as complete platform-level historical reconstruction.

## 15. Completion Report

Report:

- Implemented components.
- Actual platform capabilities.
- Git history coverage and limitations.
- Relationship types supported.
- Test results.
- Example text and JSON output.
- Remaining gaps.
- Commit identifier.

Do not claim full historical reconstruction if the platform adapter or reverse-reference capability remains unverified.
