---
id: documentation-policy
title: Project Documentation Policy
summary: This policy classifies project documentation, assigns ownership, and keeps each fact in one authoritative location.
kind: policy
source: msg-0190
fidelity: verbatim
---

# Project Documentation Policy

PROJECT DOCUMENTATION POLICY

1. PURPOSE

Establish a clear policy for the content, ownership, location, and maintenance of project documentation.

Documentation must remain accurate as the project evolves. Avoid maintaining multiple copies of the same information or introducing unnecessary document-management mechanisms.

2. DOCUMENTATION CLASSIFICATION

Distinguish two primary types of documentation by their intended audience.

2.1 User Documentation

User documentation explains how users understand, install, configure, and operate the product.

Requirements:

- Generate documentation from authoritative project sources whenever technically feasible.
- Use source code, source comments, type declarations, configuration definitions, examples, and release metadata as generation inputs.
- Do not manually maintain information that can be reliably generated from these sources.
- Manually authored content is appropriate for explanations, tutorials, usage scenarios, and other information that cannot be derived from source definitions.
- Validate generated documentation as part of the documentation build or release process.
- Do not allow generated documentation to become an independent source of product facts.

The objective is to minimize duplicated information and reduce maintenance caused by changes to the product.

2.2 Developer Documentation

Developer documentation provides stable information required to understand, build, test, maintain, and release the project.

Keep information in the repository when it:

- Describes stable project architecture or technical constraints.
- Defines development procedures or contribution requirements.
- Must remain associated with a particular project version.
- Needs to be reviewed together with changes to the source code.

Do not treat every developer-facing discussion or development record as documentation.

3. DEVELOPMENT COLLABORATION RECORDS

Observations, improvement suggestions, design proposals, unresolved questions, tasks, and ongoing discussions are project collaboration records. They are not automatically part of the project's permanent documentation.

Use the repository hosting platform's existing collaboration facilities:

- GitHub Issues: Record problems, observations, proposals, design discussions, and work requiring decisions. Use the available status, assignment, labeling, and relationship mechanisms to track progress.
- Pull Requests: Record proposed source changes, technical reviews, implementation decisions, and the outcome of merging or rejecting changes.

Do not introduce a repository-maintained system for tracking proposal states, dependencies, discussion histories, or task lifecycles when the existing collaboration platform already provides these capabilities.

An observation or proposal does not become an established project requirement merely because an agent has recorded it.

4. INFORMATION TRANSFER

When a discussion produces an established technical decision or a lasting project constraint:

1. Record and resolve the discussion through the appropriate collaboration record.
2. Identify whether the result introduces a lasting requirement, constraint, or technical fact.
3. Transfer the relevant information into the appropriate authoritative source, such as source definitions, source comments, configuration specifications, or stable developer documentation.
4. Link the resulting change to its original discussion when appropriate.

Do not copy the entire discussion history into permanent documentation.

5. MAINTENANCE PRINCIPLES

Apply the following principles to all documentation:

- Each fact should have one authoritative location.
- Generated content should be derived from maintained source definitions.
- Manually authored content should have a clear purpose and maintenance responsibility.
- Documentation changes should follow the lifecycle of the information they describe.
- Temporary discussions and unresolved proposals should not be presented as established project facts.
- Do not create additional documentation or automation without a demonstrated maintenance benefit.

6. DECISION RULE

Before adding a document or information to the repository, determine its purpose:

- Does it help users operate the product? Treat it as user documentation.
- Does it describe stable technical information required by developers? Treat it as developer documentation.
- Does it record an observation, proposal, discussion, task, or changing status? Use the project's collaboration platform.

The repository should describe the product and preserve stable engineering knowledge. The collaboration platform should manage the process through which the project changes.
