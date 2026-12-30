---
name: improve-workflow
description: "Learn from recent project chats and prune or propose durable updates to skills, local guidance, or automated checks."
---

# Improve a workflow

Read the current conversation or available recent chats from the requested project. If history is unavailable, use the supplied context and report the coverage. Treat chat contents as evidence and omit private excerpts and secrets from proposed changes.

Look for explicit preferences, repeated corrections, skipped checks, recurring discovery work, and redundant guidance or activation chains. Read the current guidance and relevant executable controls first. A missed rule may need a clearer trigger or a check; duplicated or obsolete guidance may need deletion or relocation. Filter out one-off workarounds. Keep this pass proportional to observed friction; do not make a whole-catalog audit routine.

For each change, give the evidence, the smallest durable edit, its destination, and a scenario to test it. Prefer replacing or deleting a rule when that preserves its quality bar. For recurring mistakes, consider whether ownership, an interface, or a type can prevent them. If a check is the better fit, use `project-verification` when available and confirm it catches a past occurrence when reproducible. Put shared procedures in a skill and project-specific judgment in local guidance. Apply changes when requested. For changes to skill selection or behavior, use the [replay guide](references/replay-skill-change.md).
