# Clean obsolete local branches

1. Check `git status --untracked-files=all` and `git worktree list`. Stop if work is uncommitted, an operation is in progress, a detached HEAD holds unreferenced commits, or the base is checked out elsewhere.
2. Identify the main branch and its upstream. For the common case, run:
   ```sh
   git fetch --prune --no-prune-tags origin
   git switch main
   git merge --ff-only origin/main
   git branch -vv
   ```
   Adapt the branch and remote to the repository. Prune only successfully fetched branch-tracking refs; check custom refspecs. Stop on failure or if the local base and upstream SHAs differ.
3. Consider only branches marked `gone` after a successful fetch and prune of their configured remote. Verify ambiguous remote refs with `git ls-remote --heads`. Preserve the base, protected branches, local-only branches, live upstreams, and branches used by other worktrees or active tasks.
4. Record each candidate's tip SHA. Use `git branch -d -- <branch>` if the updated base contains that tip. After squash/rebase, use `-D` only if a merged PR/MR in the same repository proves the exact local head was integrated into the base and its merge commit is reachable there. Recheck the tip and worktree before deletion. Retain anything unverified.
5. Verify the clean, synchronized base with `git status --short --branch`. Report removed branches with tip SHAs and retained candidates with reasons.

Never reset, stash, discard work, or delete remote branches, tags, or worktrees. No bulk force-delete pipeline.
