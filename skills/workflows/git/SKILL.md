---
name: git
description: "Name Git branches, write atomic commits, draft concise pull or merge requests, or explicitly clean obsolete local branches and return to the updated base branch."
---

# Git

- Follow the repository's naming, commit, and PR conventions. Where unspecified, use a short English branch name with the ticket ID when available, such as `OPS-12-restore-plan-uploads`.
- Write English commit subjects as `type(TICKET): message`, or `type: message` without a ticket.
- Keep commits atomic when practical. Group changes that serve one purpose in the same commit.
- By default, write the pull or merge request title in English and the description in French. Cover the change and its verification. Use Mermaid when a diagram clarifies the change.
- Mark your pull request as ready if you are confident in your changes. Otherwise, mark it as a draft and request feedback.
- If you are asked to merge a pull request, use the "rebase and merge feature" on GitHub. Only squash commits if asked or if the commits are badly structured.

## Cleanup

When the user requests stale local branch cleanup or a clean return to the default branch, follow the [branch cleanup procedure](references/branch-cleanup.md). Do not run it automatically after other Git tasks.
