---
name: project-verification
description: "Create or maintain project validation guidance, runnable checks, rules, and harnesses, turning repeatable engineering rules into executable guardrails. Use when onboarding a repository, to add a validation tool or enforce an invariant, to prevent a recurring failure, or to repair verification drift. To run existing checks on a change, use validate-work."
---

# Maintain project verification

Keep durable judgment in short guidance. Move mechanically checkable rules into code, types, and tests.

Find the existing validation guide, runner, and CI. Use that guide or create a linked one when needed. Keep required baseline checks and conditional checks in one place, with the command, scope, prerequisites, and whether the result blocks acceptance. For a user journey, record the entry point, action, observable success, and any manual step or cleanup.

## Find the rules worth enforcing

Read the project goals, decision records, agent instructions, code boundaries, critical flows, tests, and CI. Name the risks that matter to users. Label each candidate rule as observed behavior, inferred convention, or approved constraint. Enforce approved constraints; confirm the others first so accidental behavior does not become a rule. A failure that already happened is the best candidate: keep its smallest reproduction.

## Choose the cheapest strong control

| Rule about | First choice |
| --- | --- |
| Invalid states | Types and data modeling |
| Imports, layering, forbidden dependencies | Existing linter or architecture check, covering alternate import paths |
| Persisted invariants | Schema or database constraints |
| Behavior over many inputs or sequences | Contract, property, or model-based tests |
| Flows across boundaries | Integration or end-to-end tests with real components |
| Performance | Repeatable benchmark against a baseline |
| Whether the tests would notice a defect | Fault injection or targeted mutation |

For consequential state, math, or concurrency invariants, read the [verification methods](references/verification-methods.md) before reaching for a model or proof. For a gap in the existing toolchain, use the [check integration guide](references/adding-checks.md). When the rule requires judgment, keep it as text: a short project-wide constraint in `AGENTS.md`, scoped detail in local guidance, or a repeatable procedure in a skill. Keep one source for the rule.

For each proposal, state the rule, risk, enforcement point, existing coverage, minimal implementation, a case it must reject, a case it must accept, cost, and the judgment left to people. Recommend the smallest useful set. When asked only to assess, stop at the proposals.

## Implement and prove

Implement selected rules with the existing toolchain and a local command. Show that a representative broken case fails for the stated reason and valid behavior passes. Compare with the existing repository before making a control blocking; keep costly or uncertain checks non-blocking until calibrated. Never weaken a check or its expected result to make it pass. Exercise a representative journey when adding instructions for one.

## Prune and maintain

- Remove procedural text only when an equivalent check is present, runs on the relevant path, and is maintained. Keep intent, rationale, trade-offs, manual checks, and links to the executable rule: passing tests do not explain how to design a change.
- Remove or replace a test only after a surviving check catches the same regression or injected defect. Keep security, financial, and concurrency edge cases.
- After a failure, add the smallest negative case and strengthen the control before adding instructions. Rerun affected cases, and retire superseded rules with that evidence.
- Keep required pre-merge and deployment gates on the exact revision. Save cost through targeted or scheduled runs of the other checks.

Report product regressions against the expected behavior, what each control leaves unverified, and which checks could not run. The [worked examples](references/examples.md) show the selection on a forbidden dependency, a money invariant, a state transition, and a concurrency model; read them when a choice is unclear.
