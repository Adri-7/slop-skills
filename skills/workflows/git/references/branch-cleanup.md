# Clean obsolete local branches

Clean the requested repository only. Default to the repository's main branch (usually `main`) and its configured upstream. Do not remove remote branches, tags, stashes, or worktrees.

1. Inspect `git status --porcelain --untracked-files=all` and `git status`, the current branch, `git remote -v`, and `git worktree list`. If there are staged, unstaged, or untracked changes, an in-progress merge/rebase, a detached HEAD with commits not reachable from a branch or tag, or a requested base checked out elsewhere, stop before switching or deleting. Never stash, discard, or reset user work to make cleanup proceed.
2. Confirm the base branch and upstream. Fetch and prune each relevant remote with `git fetch --prune --no-prune-tags <remote>` (usually `origin`). Check configured fetch refspecs for custom mappings that would prune tags or local branches; skip pruning that remote until a safe branch-only refspec is established. A failed or partial fetch is not evidence that a branch was deleted.
3. Switch to the base branch with `git switch <base>`, then `git merge --ff-only <upstream>`. Confirm their commit SHAs match. If the branch is ahead, diverged, missing its upstream, or cannot be switched, stop without resetting or deleting branches.
4. List the local branches and upstreams:
   ```sh
   git for-each-ref --format='%(refname:short) %(upstream:short) %(upstream:track) %(upstream:remotename) %(upstream:remoteref)' refs/heads
   ```
   Consider only branches whose configured remote upstream is gone after a successful fetch. If the remote has a restricted refspec or the result is ambiguous, verify the exact remote ref with `git ls-remote --heads <remote> <remote-ref>`. Preserve local-only branches, branches with live upstreams, protected branches, the base, and branches used by another worktree or active task.
5. For each candidate, record its tip SHA and verify that it is integrated into the updated base:
   - If `git merge-base --is-ancestor <tip-sha> <upstream>` succeeds, use `git branch -d -- <branch>`.
   - For squash/rebase merges that rewrite commits, check the merged PR/MR in the same repository: its source branch and exact recorded head SHA must match the candidate, its destination must be the selected base, and its merge commit must be reachable from the updated upstream. Only with that evidence, recheck the local tip and worktree usage, then use `git branch -D -- <branch>` if safe deletion refused. Do not infer a merge from a branch name or its absence on the remote.
   - If integration or ownership cannot be proved, retain the branch and report why. Ask before force-deleting unmerged or unverified work.
6. Verify `git status --short --branch`, the current base/upstream commit SHAs, and the remaining local branches. Report the removed branches (with tip SHAs), retained candidates and reasons, and whether the base is clean and synchronized. A repeated cleanup should find nothing else to remove.

Use native Git commands rather than shell-specific parsing or a bulk force-delete pipeline.
