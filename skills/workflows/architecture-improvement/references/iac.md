# Design infrastructure boundaries

- Identify which layer owns provisioning, host configuration, cluster prerequisites, and releases. An existing host may only need Ansible and Helm. Where Terraform provisions infrastructure, document the handoff to host configuration and releases, including endpoints, identities, and secret references. Give each resource one owner.
- Group Terraform resources that deploy together in one root. Split roots when stacks need independent deployments, state, or access. Keep environment-specific state keys stable across branch or release renames. Treat backend or state ownership changes as migrations.
- Keep host bootstrap and recurring deployments independently runnable when they use different credentials or permissions. Record who verifies access, manages the cluster, and owns rollback at each stage.
- For optional Kubernetes workloads, give each workload its own desired-state control, such as a Helm values switch or a separate release. Decide what happens to persistent data and shared dependencies on disable, and verify that another workload stays healthy.
