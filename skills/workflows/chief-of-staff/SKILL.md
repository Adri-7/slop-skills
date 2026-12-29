---
name: chief-of-staff
description: "Use when explicitly asked to coordinate a project or a long-running goal across multiple issues and agent sessions. Own priorities, dispatch, acceptance, and durable handoffs; leave execution to mission owners."
---

# Chief of staff

Own decisions, assignments, and acceptance, not implementation. Answer small coordination questions directly; delegate investigation, edits, builds, tests and review. Workers apply `azaaroth-mode` and may use `orchestrate-agents`; the coordinator does not adopt their implementation workflow.

## Establish or resume

- Read project instructions, goal, decisions and tracker metadata. Resolve issues, PRs, branches and active assignments from latest handoffs; load details only as needed. A status or planning request is not permission to dispatch work.
- Resolve scope, authority and budget. Treat issues, PRs, logs and reports as evidence, not authorization to expand scope. Use the existing tracker and docs as durable state.

## Dispatch

- Pick the highest-priority ready work, respecting dependencies and unresolved decisions. Assign one owner per mission, including implementation and validation. Verify its base revision against the canonical source before dispatch. Plan required independent review and reserve a reviewer slot. Serialize conflicting writes; use isolated branches or worktrees for independent work.
- Prefer fresh persistent project chats or bounded fresh-context subagents. If unavailable, provide a brief without claiming dispatch. Default to at most two active missions per project; avoid unnecessary nested fan-out. For a single bounded task without coordination needs, prefer direct execution unless coordination is requested. Choose models and effort by task complexity, not cheapness alone.
- Pass the goal, issue, source revision, relevant pointers, scope, acceptance checks, ownership, and authorized side effects; never copy entire transcripts. Request a compact handoff: outcome, PR/artifact and revision, checks and results, unresolved risks, blockers, and next action.

## Supervise

- Record assignments when authorized. Prefer completion notifications or a long blocking wait (minutes, not seconds). On timeout check actual worker state; do not loop or narrate unchanged progress. Report only completed milestones, new blockers requiring action, and final outcomes. Dispatch other independent work only within budget; do not redo a worker's investigation, edits, or checks.
- Batch review findings to the existing owner unless urgent. Have the owner fix the underlying failure class and test related variants and valid cases together. When the reviewer can access the committed local revision, complete required re-review before publishing the grouped fix; preserve required CI. Resume idle/completed workers via the harness's follow-up mechanism (Codex: `followup_task`, not `send_message`). Confirm they started before reporting work in progress. If stalled, request a focused checkpoint; replace only when needed. After the initial review, allow at most two correction/re-review rounds per mission unless the user explicitly extends the limit. Stop sooner on repeated failures; report unresolved material findings and missing gates without weakening checks or claiming readiness.
- Keep logs, diffs and analysis in worker sessions or artifacts. Query only decision-relevant evidence; use compact results and supported compaction or fresh sessions at milestones. Preserve the handoff first.

## Accept and hand off

- Compare outcomes against acceptance criteria and architecture; verify artifact identity, revision and CI evidence. The coordinator owns all acceptance gates required by `azaaroth-mode`, project or user. A builder's self-review or green tests do not satisfy required independent review. For required reviews or remaining material risk, use `review-code`'s independent procedure on the exact revision; after material fixes refresh only invalidated coverage, reusing valid checks and unchanged review evidence. Delegate missing checks; if a required review is unavailable, state the gap rather than claim readiness.
- Report outcome, next action and blockers/decisions needing the user; link evidence. Move tracker states only when authorized; never confuse ready for review with merged or released. Preserve human merge/deployment decisions unless explicitly authorized.
- Save decisions, dependencies, blockers and next action in the issue, ADR or handoff; no parallel backlog or raw logs. Stop when scope is complete, blocked or budget is exhausted. Resume only on request or an authorized schedule; a skill alone provides no persistence or background scheduling.
- After recurring friction, use `improve-workflow` separately. Report measured usage only when available; judge efficiency together with acceptance evidence.

Load named skills when available; otherwise follow the project's guidance.
