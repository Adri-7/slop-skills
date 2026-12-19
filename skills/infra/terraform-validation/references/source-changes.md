# Terraform source changes

## Resource addresses

- Preserve the association between real objects and Terraform addresses. For named instances, use stable `for_each` keys known at plan time. Check existing addresses and whether inputs allow duplicate names before changing identity, including moves between `count` and `for_each`.
- If an address must change for the same object in the same state, declare the old-to-new mapping with `moved` when supported. Check the plan for each affected state for the expected moves and any unintended deletions or replacements. Retain the mapping while supported deployments may still use the old address.

## Module contracts and versions

- Inspect existing callers and output types. Compare the before-and-after plan values and types when known, including distinctions between tuples, lists, and sets. Preserve input defaults and output contracts unless the request changes them. Use explicit types for new inputs and expose only the values callers need.
- Check `required_version` and the runtime and providers used by CI before using newer features. Use `.terraform.lock.hcl` for provider selections. For external modules, use the registry version constraint or Git ref required by the project. Review version and lockfile changes together when upgrading dependencies.

## Dependencies and secrets

- Use expression references when a resource needs another resource's value. Reserve `depends_on` for a dependency Terraform cannot infer from expressions. Ordering through `depends_on` cannot make unknown `for_each` keys available at plan time.
- Treat `sensitive` as redaction for human-readable output. Values can still be recorded in saved plans and state. Trace secrets through inputs, resources, and data sources. To keep a secret out of those artifacts, prefer retrieval by the workload at runtime or ephemeral values with write-only arguments supported by the Terraform and provider versions.

## Native tests

- Follow the project's test layout and runtime version. For an invariant that can be evaluated at plan time, use `command = plan`. Iterate over sets or compare them as sets. If an assertion needs a value that only exists after apply, use an apply-mode test with mocks when they can exercise the invariant, or use the project's isolated integration target when the real provider behavior matters.
- Check uncertain attribute types with `terraform providers schema -json` from the initialized root. Run the focused `terraform test` and confirm it fails for a representative violation when practical. Report mocked cases and real provider integration separately.

[Refactoring modules](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring) · [Native tests](https://developer.hashicorp.com/terraform/language/tests) · [Dependency lock file](https://developer.hashicorp.com/terraform/language/files/dependency-lock)
