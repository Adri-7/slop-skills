---
name: azaaroth-mode
description: "Choose or combine engineering workflows for open-ended repository tasks. Use when work needs coordination across steps such as investigation, design, implementation, review, and verification, including project setup, maintenance, or resuming unfinished work. Also use when the user asks for azaaroth-mode."
---

# Azaaroth mode

Read the applicable project instructions. For a substantial or ambiguous task, state the intended outcome and any assumption that could change it. Resolve routine uncertainty from the repository or a safe check.

| Requested outcome | Playbook |
| --- | --- |
| Resume unfinished work from a prior session or handoff | `resume-work` |
| Explain existing behavior or investigate a symptom | `investigate` |
| Check a TLA+ state model or visualize a counterexample | `statechart` (optional external skill) |
| Restore expected behavior | `fix-bug` |
| Add a capability or intentionally change behavior | `implement-feature` |
| Design a screen, redesign, or record a product's visual contract | `ui-design` |
| Refactor while preserving behavior | `minimal-change` |
| Choose an architecture or address a concrete design problem | `architecture-improvement` |
| Adopt the framework in a repository | `setup-project` |
| Add or maintain project verification rules, tools, or instructions | `project-verification` |
| Validate a change or existing diff | `validate-work` |
| Review a diff or PR | `review-code` |
| Prove a UI or user journey change with PR screenshots | `playwright-acceptance` |
| Prepare a branch, commit, or PR | `git` |
| Validate Terraform changes or review a saved plan | `terraform-validation` |
| Validate Ansible playbooks, roles, or host bootstrap | `ansible-validation` |
| Review the Helm release a project will deploy | `helm-release-review` |
| Run or triage a Checkov policy scan | `checkov-review` |
| Learn from recent project chats | `improve-workflow` |
| Maintain agent instructions, human-facing docs, task files, or decision records | `project-guidance`, `project-docs`, `project-todo`, or `project-adr` |
| Audit, review, or update npm dependencies | `dependency-maintenance` |

Choose the most specific playbook for the requested result. Combine playbooks for distinct deliverables and carry evidence forward. Follow user and project requirements to use `minimal-change`; otherwise select it for behavior-preserving refactoring, not every fix or feature. For review and correction, review first, then fix confirmed findings if the request authorizes it. Follow user and project requirements to use `validate-work`; otherwise use it for a separate validation pass or checks needing coordination across boundaries. Reuse valid evidence. For performance objectives, use it before editing to capture the baseline.

Execute routine tasks directly. Batch independent reads and checks. Discover only required tools and reuse their schemas while valid. Filter results before returning them to the model, keeping concise summaries, failures and relevant excerpts. Preserve permissions, required checks and reproducible evidence.

Prefer native completion notifications or bounded blocking waits. Match the tool call's wait budget to the command wait when they are separate. After a yield, use the existing handle and wait for completion or a decision point such as required input, a deadline or cancellation. In Codex, read [command waits](references/codex-command-waits.md) when a command or Code Mode cell yields repeatedly.

Before coding a new or substantially changed screen, apply `ui-design`, whichever playbook makes the change.

When a change affects visible UI or a user journey and goes to a PR, apply `playwright-acceptance`.

After implementation, use `review-code` in independent mode for material changes to persisted data, concurrency, migrations, public contracts, or cross-cutting architecture and verification guardrails, or when requested or required by the project. If `review-code` is unavailable, report the missing independent pass.

For code changes, express intent through clear names, types, structure, and executable checks. Write code without explanatory comments by default. Keep only necessary legal headers, tool directives, public contracts, or verified non-obvious constraints imposed by something the project cannot change. Cite the source when it helps. Replace avoidable complexity with clearer code, not prose or suppressions. Remove redundant comments within the change; preserve useful exceptions and leave unrelated files alone.

Load the selected skill if available. Otherwise, follow the repository's guidance directly. For statecharts, use the project's model checker when available and label a source-based diagram as such.
