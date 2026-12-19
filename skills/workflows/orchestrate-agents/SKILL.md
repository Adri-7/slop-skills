---
name: orchestrate-agents
description: "Choose, brief, and coordinate Codex subagents when the user asks for delegation, model or reasoning routing for workers, or a swarm. Complements task-specific workflows with a small agent budget."
---

# Orchestrate agents

The main agent owns the user's objective, decisions, integration, and final verification. Follow the task's existing workflow.

## Decide what to delegate

- Work solo by default and honor explicit delegation requirements. Delegate an independent, bounded task when it saves meaningful time, isolates bulky context, or provides a second judgment that could change the result. Keep short tasks and tightly coupled steps in the main thread. Use a tool directly for deterministic checks.
- Use one worker for a useful parallel branch while you advance another. Start at most two workers total per request by default, including reviewers and retries. Expand for an explicit larger budget or a clear benefit from a requested swarm. In a swarm, launch ready, independent assignments in waves and reassess before each wave. Keep delegation one level deep.
- For a consequential change with acceptance criteria that tests leave uncovered, use one fresh read-only verifier when delegation is authorized. Give it the user requirements, the exact diff or artifact, and the relevant checks. Save the slot before assigning other work.
- Before splitting writes, agree on the interfaces and assign disjoint files and an integration owner. Sequence changes when their boundary is unsettled. Verify the combined result.
- Read [orchestration patterns](references/orchestration-patterns.md) when the user names a pattern or you need to choose between splitting work, getting independent review, and comparing competing solutions.

## Choose the model and effort

Choose the least costly model and effort likely to finish the assignment within the session's controls. For example, Luna can gather focused evidence and Sol can handle scoped edits or reviews. Keep ambiguous or consequential decisions in the main thread. Use a stronger worker or more effort when a distinct question warrants it.

When choices are limited, weigh delegation against the actual session defaults. Stay in the current subscription session, prefer Standard speed, and reduce fan-out when remaining usage is known to be tight.

## Brief, collect, and stop

- Start with fresh context when available. Give each worker one question or deliverable, pointers to relevant material, the acceptance check, ownership or read-only scope, and any governing constraints. Include prior decisions only when needed. Ask for the result, evidence or changed files, validation, and blockers in a short reply. Keep raw logs in source artifacts unless needed for a decision.
- While workers run, advance independent work and wait at dependency boundaries. Stop superseded work. Reuse an existing worker for a narrow follow-up when its context still helps. Add a new pass only when evidence needed to finish is missing.
- Resolve disagreements against the source or a targeted check. Verify the integrated result and give one answer. When delegation materially shaped the result, mention the roles used and any remaining gap. Report usage only when measured.
