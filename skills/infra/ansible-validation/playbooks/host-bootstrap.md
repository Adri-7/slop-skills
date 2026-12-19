# Verify a host bootstrap

1. Reproduce the intended starting state on a disposable host using the project's bootstrap entry point. Confirm the selected host, expected SSH host key, initial account, and resulting deployment identity. Use disposable credentials. If the design separates maintenance and deployment credentials, verify that each is used only for its intended role.
2. Run the project's preview mode, then apply on the disposable host. Verify a fresh login and the expected sudo and firewall behavior from the operator's side. When the task changes access on a live host and the run is authorized, preserve a recovery path and verify a second session before retiring the original access.
3. Rerun the same bootstrap. Expect no unexpected changes, restarts, or loss of access. Where the launcher validates target identity or credentials, exercise the rejection path with an incorrect host key or the wrong disposable identity.
4. Record the controller and entry point tested, access checks, repeat-run result, and any behavior the test host could not exercise. Clean up the disposable target and credentials.
