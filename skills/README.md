# Skill catalog

Choose a skill by task. Each skill follows the target repository's guidance.

## Workflows

### Start and resume

| Skill | Purpose |
| --- | --- |
| [azaaroth-mode](workflows/azaaroth-mode/SKILL.md) | Choose a workflow and apply the project's rules. |
| [orchestrate-agents](workflows/orchestrate-agents/SKILL.md) | Delegate independent work in Codex with a small agent budget. |
| [chief-of-staff](workflows/chief-of-staff/SKILL.md) | Coordinate a long-running project across issues and agent missions. |
| [setup-project](workflows/setup-project/SKILL.md) | Set up agent guidance and a validation baseline. |
| [in-your-own-words](workflows/in-your-own-words/SKILL.md) | Restate the user's intent in plain language. |
| [resume-work](workflows/resume-work/SKILL.md) | Reconstruct an unfinished task and continue from its checkpoint. |

### Build and review

| Skill | Purpose |
| --- | --- |
| [investigate](workflows/investigate/SKILL.md) | Explain or diagnose existing behavior in read-only work. |
| [fix-bug](workflows/fix-bug/SKILL.md) | Diagnose and verify a behavior correction. |
| [implement-feature](workflows/implement-feature/SKILL.md) | Implement and verify an intentional behavior change. |
| [ui-design](workflows/ui-design/SKILL.md) | Design a screen before coding it and keep a product's visual contract. |
| [minimal-change](workflows/minimal-change/SKILL.md) | Simplify or refactor while preserving behavior. |
| [architecture-improvement](workflows/architecture-improvement/SKILL.md) | Choose useful designs and improve architecture incrementally. |
| [review-code](workflows/review-code/SKILL.md) | Find concrete defects in a code change. Supports independent review. |
| [git](workflows/git/SKILL.md) | Name branches, write atomic commits, draft pull or merge requests, and clean obsolete local branches. |

### Verification and workflow improvement

| Skill | Purpose |
| --- | --- |
| [project-verification](workflows/project-verification/SKILL.md) | Turn repeatable rules into executable checks and maintain validation guidance and tools. |
| [validate-work](workflows/validate-work/SKILL.md) | Plan or run checks and report evidence for a change. |
| [playwright-acceptance](workflows/playwright-acceptance/SKILL.md) | Run a local UI acceptance pass, review new screens independently, and add screenshots to the PR without pushing to its branch. |
| [improve-workflow](workflows/improve-workflow/SKILL.md) | Improve or prune guidance and checks based on observed friction. |

### Project maintenance

| Skill | Purpose |
| --- | --- |
| [project-guidance](workflows/project-guidance/SKILL.md) | Maintain minimal, selective agent guidance. |
| [project-docs](workflows/project-docs/SKILL.md) | Keep useful documentation accurate and concise. |
| [project-todo](workflows/project-todo/SKILL.md) | Prepare and close tracked work. |
| [project-adr](workflows/project-adr/SKILL.md) | Preserve the rationale for significant lasting choices. |
| [dependency-maintenance](workflows/dependency-maintenance/SKILL.md) | Audit, review, and update npm dependencies, including Dependabot changes. |

## Infrastructure

| Skill | Purpose |
| --- | --- |
| [ansible-validation](infra/ansible-validation/SKILL.md) | Validate playbooks and roles, including host bootstrap and idempotence. |
| [helm-release-review](infra/helm-release-review/SKILL.md) | Review the release rendered with its actual deployment inputs. |
| [terraform-validation](infra/terraform-validation/SKILL.md) | Validate Terraform changes and review saved plans. |
| [checkov-review](infra/checkov-review/SKILL.md) | Run an IaC policy scan and triage findings and exceptions. |
