---
name: project-docs
description: "Maintain human-facing project documentation. Use to correct, shorten, or remove existing docs, or record essential information that has no maintained home."
---

# Maintain project documentation

- A code change needs a docs edit only if it invalidates a documented fact or creates a gap that would block a reader, cause a concrete mistake, or hide a consequential decision.
- Apply that same test to every section, paragraph, and example you touch. Delete what fails it, including entire pages when they have no remaining purpose. Keep non-obvious decisions, constraints, contracts, and useful procedures; link to the maintained source for facts that code, configuration, tests, or existing docs already make easy to find. Add a page only when essential information has no suitable home.
- Use a small diagram in docs or status updates when it makes a flow, decision, or set of dependencies easier to follow. Prefer Mermaid where it renders.
- Verify retained facts against the project. Update incoming links when removing a page. Check changed links and run changed commands when practical within scope.

## README

- State what the project does and the reader's first useful action. If they need a quick start, give the shortest working path with essential prerequisites and copyable commands from the real entry points.
- Link to procedures readers actually need. After shortening a README, reread it end to end and run the retained quick start as written when it can run locally within scope.
