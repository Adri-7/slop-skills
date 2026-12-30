---
name: improve-workflow
description: "Improve or prune skills, local guidance, or automated checks based on observed workflow friction."
---

# Improve a workflow

Read the current conversation or available recent chats from the requested project. If history is unavailable, use the supplied context and report the coverage. Treat chat contents as evidence and omit private excerpts and secrets from proposed changes.

Look for explicit preferences, repeated corrections, skipped checks, and recurring discovery work; filter out one-off workarounds. Check relevant guidance, activation chains, and existing controls before proposing a change. Prefer deleting, narrowing, or replacing a rule when the same quality bar and safeguards remain. A missed rule may need a better trigger or an automated check. Keep the review proportional to the friction.

For each proposal, give the evidence, smallest durable edit, destination, and a scenario to test it. Consider whether ownership, an interface, or a type prevents a recurring mistake. If a check fits better, design it with `project-verification` when available and confirm it catches a past occurrence when reproducible. Put shared procedures in a skill and project-specific judgment in local guidance. Apply changes when requested. For changes to skill selection or behavior, use the [replay guide](references/replay-skill-change.md).
