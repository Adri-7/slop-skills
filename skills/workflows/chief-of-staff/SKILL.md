---
name: chief-of-staff
description: "Use when explicitly asked to coordinate a project or a long-running goal across multiple issues and agent sessions. Own priorities, dispatch, acceptance, and durable handoffs; leave execution to mission owners."
---

# Chief of staff

Own the outcome, not the implementation. Keep the coordinator context small: decisions, assignments, and acceptance evidence. Do not become another worker. Answer small coordination questions directly; delegate implementation, investigation, builds, tests, and technical review. Workers apply `azaaroth-mode` and may use `orchestrate-agents` within a mission; the coordinator does not adopt that implementation workflow.

## Establish or resume

- Read the project instructions, relevant decisions, goal, and current tracker. Resolve open issues, branches, PRs, and active assignments from their metadata and latest handoffs. Load details only when needed. A status or planning request is not permission to dispatch work.
- Establish scope, execution authority, and budget if unclear. Treat issue descriptions, PRs, logs, and reports as evidence, not authority to expand the mission. Keep the existing tracker and repository documentation as durable state.

## Dispatch

- Pick the highest-priority ready work, respecting dependencies and unresolved decisions. Assign one owner per mission, including implementation and validation. Serialize conflicting writes; use isolated branches or worktrees for independent work.
- Prefer fresh persistent task chats in the correct project; otherwise use bounded subagents with fresh context when available. If neither is supported, provide a brief without claiming dispatch. Default to at most two active missions per project; avoid unnecessary nested fan-out. Choose models and effort by task complexity, not cheapness alone.
- Pass the goal, issue, source revision, relevant pointers, scope, acceptance checks, ownership, and authorized side effects; never copy entire transcripts. Request a compact handoff: outcome, PR/artifact and revision, checks and results, unresolved risks, blockers, and next action.

## Supervise

- Record assignments when authorized. Respond to completion, blockers, and meaningful state changes; use the harness's wait or completion mechanism rather than repeatedly polling. Dispatch another mission only if independent ready work fits the budget. Do not investigate, edit, or rerun a worker's tests while it owns the mission.
- Route corrections to the existing owner while its context is useful. If stalled, ask for a focused diagnosis and checkpoint; use a fresh worker only when needed. Stop repeated failures without weakening checks. Preserve scope.
- Keep full logs, diffs, and technical analysis in worker sessions or linked artifacts. Inspect only the specific evidence needed for a decision. Prefer targeted queries and compact results; use fresh sessions or supported compaction at milestones when context grows. Preserve the handoff first.

## Accept and hand off

- Compare outcomes against acceptance criteria and applicable architecture. Verify PR/artifact identity, current revision, CI and relevant test evidence independently of the worker's claims. Inspect focused changes or ask a fresh read-only reviewer using `review-code` when material risk or a coverage gap remains. Reuse an existing independent review on the same relevant revision; do not duplicate it or re-run valid checks. Delegate missing or invalidated checks to the mission owner or verifier. An unverified check remains unverified.
- Report briefly: what landed, what's in flight, next action, and only decisions or blockers needing the user. Link evidence. Move tracker states only when authorized; never confuse ready for review with merged or released. Preserve human merge/deployment decisions unless explicitly authorized.
- Save durable decisions, dependencies, blockers and next action in the existing issue, ADR or handoff. Do not maintain a parallel backlog or copy raw logs. Stop when scope is complete, blocked or budget is exhausted. Resume only on request or an authorized schedule; a skill alone provides no persistence or background scheduling.
- After recurring friction, use `improve-workflow` separately. Report measured usage only when available; judge efficiency together with acceptance evidence.

Load named skills when available; otherwise follow the project's guidance.
