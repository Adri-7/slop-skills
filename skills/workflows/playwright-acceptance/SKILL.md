---
name: playwright-acceptance
description: "Run a local Playwright acceptance pass on fictitious data and put screenshots in the pull request. Required before opening or updating a PR that changes visible UI or a user journey. Skip changes with no user-visible effect."
---

# Playwright acceptance

A PR that changes what a user sees or does is not ready until this pass succeeds and its screenshots are in the description.

1. List the affected journeys and the states that prove the change (result, plus relevant empty, error, or narrow-viewport states). Keep only the captures a reviewer needs.
2. Start the app locally with the project's documented commands, on fictitious data. Never use production, real accounts, or real personal data: captures of a public repository are public.
3. Drive each journey through the UI with Playwright, reusing the project's suite, fixtures, and config. Assert the expected outcome before each capture; a screenshot alone proves nothing. Keep one-off scripts and captures outside the commit unless the project keeps such tests.
4. Open every capture and check it shows the intended state. After a later UI change, rerun and replace the affected captures. For a new or substantially changed screen, run the [independent visual review](references/visual-review.md) before publishing.
5. Publish them from inside the target repository with the script bundled in this skill:

   ```sh
   uv run --script <skill-dir>/scripts/publish_screenshots.py pr-<branch-or-number> home.png error.png
   ```

   It needs uv, Git, and push access. It adds the files to the orphan `pr-assets` branch of `origin` without touching the working tree or the PR branch, and prints Markdown image links. Never commit captures to the PR branch, even temporarily: each push reruns CI. Keep `pr-assets`, since deleting it breaks the images. If an external service builds every pushed branch, exclude `pr-assets` there.
6. Add the images to the PR description, each with a one-line caption of what it shows, and state the journeys checked. Editing the description needs no push.

If the app cannot run or publishing is refused, say so in the PR with the missing prerequisite and leave it in draft. Do not substitute mockups or claim the pass.
