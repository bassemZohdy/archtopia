# DevOps Practices Reference

This file adds to `../instructions.md`. The tools, the strategies, the principles of GitOps,
the DORA metrics and the release types stand there and are not repeated here.

**Source:** Kubernetes documentation, GitOps best practices, Google SRE, Continuous Delivery

## Strategy Comparison

| Strategy | Downtime | Cost | Complexity | Rollback |
|----------|----------|------|------------|----------|
| **Blue-Green** | Low when cutover is validated | Parallel capacity | High | Traffic switch only while state-compatible |
| **Canary** | Depends on routing, capacity and health | Variable | Medium | Stop exposure; reconcile affected state |
| **Rolling** | Depends on readiness, draining and capacity | May need surge capacity | Medium | Requires mixed-version/state compatibility |
| **Recreate** | Yes | Low | Low | Slow |

Separate application rollback from data recovery. Account for writes since cutover,
schema compatibility, replay and reconciliation before restoring or switching back.
Use expand/migrate/contract changes and verify quantitative promotion/abort criteria.

## Rollback Triggers

- Error rate exceeds threshold
- Performance or error-budget degradation beyond the workload's adopted threshold
- Critical bug discovered
- Security vulnerability identified
- Data integrity issue

## CI/CD Practices

| Practice | Description |
|----------|-------------|
| **Fast builds** | Keep commit-stage feedback short (about 10 minutes is a common goal); set the target from measured team feedback needs |
| **Automated rollback** | Quick recovery capability |
| **Infrastructure tests** | Validate before deploy |
| **Externalized configuration** | Config outside code |

## Quality Gates

Adopt gates against the workload's SLOs, risk and measured baseline; coverage
alone does not prove correct behavior.

| Gate | Metric | Threshold |
|------|--------|-----------|
| **Coverage** | Critical behavior exercised | Project-defined threshold and review |
| **Security** | Vulnerability findings | Risk-based release policy |
| **Performance** | Response time | Workload SLO and measured baseline |
| **Complexity** | Cyclomatic | Risk-adjusted review threshold |

## Environment Parity

| Environment | Parity with production |
|-------------|------------------------|
| **Local** | Low |
| **Development** | Medium |
| **Staging** | High |

## Kubernetes

### More Components

| Component | Description |
|-----------|-------------|
| **StatefulSet** | Stateful applications |
| **DaemonSet** | Node-level services |
| **Job/CronJob** | Batch workloads |

### More Practices

| Practice | Description |
|----------|-------------|
| **Startup probes** | Give a slow start time before the liveness probe counts |
| **Pod Security Standards** | Enforce security policies |
| **RBAC** | Role-based access control |
| **Secrets Management** | External secrets operators |

### Objects

| Object | Purpose |
|--------|---------|
| **Namespace** | Resource grouping/scoping; combine RBAC, quotas and network policies for isolation |
| **Label** | Resource organization |
| **Annotation** | Non-identifying metadata |
| **Finalizer** | Delays deletion until cleanup obligations complete |
| **Owner Reference** | Garbage collection |
