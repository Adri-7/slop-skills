# Orchestration patterns

**Orchestrator** means the main agent that owns the outcome. A **worker** handles one scoped assignment. **Fan-out** is the number of workers launched in parallel. A **swarm** is an explicit request to coordinate multiple workers. Choose what they will do from the patterns below and apply the budget in the main skill.

The five patterns follow [YK Sugi's Google Cloud guide](https://codelabs.developers.google.com/agent-orchestration-patterns-antigravity?hl=en). The Codex defaults below are working choices. The studies evaluate specific models, tasks, and budgets.

## Builder and verifier

Use when a material change needs an independent check against the original request. The main agent or a worker builds. Give one fresh, read-only verifier the requirements, final diff or artifact, and relevant tests. Ask for concrete mismatches and evidence, without passing along the builder's verdict. The main agent checks findings and fixes confirmed gaps.

Huang et al. found that intrinsic self-correction could degrade performance on reasoning tasks without external feedback. This supports seeking independent evidence. The paper did not measure fresh-thread Codex reviews. [ICLR 2024 paper](https://arxiv.org/abs/2310.01798)

## Parallel lanes

Use when lanes produce different deliverables that can be checked independently. Agree on shared interfaces and, for code, the base revision. Give each lane a distinct write scope. The integrator runs a combined check even when every lane passes locally. Keep a single owner when decisions or edits in one lane are likely to invalidate another.

Kim et al. found gains on a parallelizable finance benchmark and losses on a sequential planning benchmark. CooperBench measured lower success for agent pairs on coding tasks designed around potential interference. Together they motivate checking actual dependencies and integration cost before fanning out. [Scaling Agent Systems](https://arxiv.org/abs/2512.08296) · [CooperBench](https://arxiv.org/abs/2601.13295)

## Best of N

Use when one approach has stalled or the upside is substantial and a reproducible test or benchmark can choose among candidates. Start with two attempts total, counting a usable existing attempt. Give attempts the same starting point, criteria, and evaluation method. Isolate competing edits. Select by the agreed result and stop when the acceptance threshold or planned attempt limit is reached.

Brown et al. found that repeated sampling increased the chance of producing a correct candidate on verifiable tasks. Their reported SWE-bench increase came from a run with 250 samples per problem. A two-attempt run on Codex has a different cost and an unmeasured gain. [Large Language Monkeys](https://arxiv.org/abs/2407.21787)

## Model council

Use for a consequential choice, such as an architecture decision, where trade-offs matter and a single automated score would miss them. Start with two independent, short proposals using distinct models if available. Set criteria first. In the subscription budget, the main agent compares anonymized proposals and keeps the decision. Add a separate jury only when its answer could justify the extra work.

Verga et al. found that diverse model panels improved agreement with human judgments on their text-evaluation datasets. That result concerns the judging stage. Proposal quality and architecture outcomes are separate questions. [Replacing Judges with Juries](https://arxiv.org/abs/2404.18796)

## Specialist review

Use when a change has two distinct consequential risks. Give each read-only reviewer one lens and the same artifact and requirements. For example, assign one to API compatibility and one to data migration. Consolidate findings, verify them, and recheck only material issues that remain after fixes. A single focused verifier covers routine cases.

In ChatEval's text-evaluation experiments, diverse role prompts improved the debate setup compared with identical roles. That result motivates distinct review lenses. The impact on defect detection in the current repository remains to be measured. [ChatEval, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html)

## Coordination defaults

- **Chief of Staff** means one owner for delegation, decisions, and integration. This is the role Lauren Tan describes in her interview with Matt Pocock. [Interview at 42–49 min](https://www.youtube.com/watch?v=MN9dGgmLyso&t=2520s)
- **Standalone brief** means a scoped assignment with source pointers, a check, and a short expected return. Fresh context and pointers come from Pocock's `ea`. Explicit acceptance, isolated writes, and consolidated reporting come from pstack's `swarm`. [EA](https://github.com/mattpocock/skills/blob/main/skills/in-progress/ea/SKILL.md) · [pstack Swarm](https://github.com/cursor/plugins/blob/main/pstack/skills/swarm/SKILL.md)
