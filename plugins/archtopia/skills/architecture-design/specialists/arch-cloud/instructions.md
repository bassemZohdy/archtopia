---
name: arch-cloud
description: Design cloud-native architecture. Use when designing cloud architectures, applying Well-Architected reviews, planning landing zones and workload identity, evaluating multi-cloud or hybrid strategies, optimizing cloud costs and egress, or migrating to cloud.
---

# Cloud-Native Architecture

Systematic approach to designing cloud-native systems.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Keep standalone tasks
within their requested scope. Use `assets/architecture-template.md` and record workload constraints, dated regional/quota/rate evidence, identity boundaries, data residency, recovery and exit decisions.
Return evidence-linked proposals and VER plans, not invented approvals or delivery proof.

## Controls from the catalog

The catalog holds controls with an ID, a requirement, checks and a source.
Use them for a design and for a review, so that the advice can be checked.

1. Read `../../catalog/by-skill.md`, the row `arch-cloud`. It names the groups and says how many to load.
2. Pick the groups from the identity boundaries, the regions and the recovery goals of this task, not from habit.
3. Open the index of each group. Name the ID, the requirement and what the evidence shows.
4. In a design, tie each control to a risk and to a part of the platform. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
5. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
6. When no control fits, write the finding without an ID. Never make up an ID.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

Separate architecture/IaC proposals from provisioning. Confirm target account,
region, environment, permissions and cost exposure before an authorized apply;
a design request alone does not authorize creating or changing cloud resources.

```
1. Define Requirements → What do we need?
2. Choose Provider → AWS, Azure, GCP, or multi-cloud?
3. Design Architecture → Apply cloud patterns
4. Optimize Costs → FinOps practices
5. Implement → Use managed services
```

## Step 1: Well-Architected Framework

### AWS Pillars

| Pillar | Focus |
|--------|-------|
| **Operational Excellence** | Run and monitor systems |
| **Security** | Protect data and systems |
| **Reliability** | Recover from failures |
| **Performance Efficiency** | Use resources efficiently |
| **Cost Optimization** | Avoid unnecessary costs |
| **Sustainability** | Minimize environmental impact |

### Azure Pillars

| Pillar | Focus |
|--------|-------|
| **Reliability** | Resilience and recovery |
| **Security** | Defense in depth |
| **Cost Optimization** | Maximize value |
| **Operational Excellence** | Simplify operations |
| **Performance Efficiency** | Scale effectively |

## Step 2: Cloud Patterns

Before selecting a managed service, record its workload fit, regional and quota
dependencies, identity model, failure and recovery behavior, data residency,
egress/data-gravity cost, operational ownership and exit implications. Prefer a
managed service when its operational reduction outweighs lock-in and platform
coupling for the stated requirements.

### Compute Patterns

| Pattern | Use Case | Services |
|---------|----------|----------|
| **Containers** | Microservices, portability | ECS, EKS, AKS, GKE |
| **Serverless** | Event-driven, APIs | Lambda, Functions |
| **VMs** | Legacy, specific OS | EC2, VMs, Compute Engine |

### Data Patterns

| Pattern | Use Case | Services |
|---------|----------|----------|
| **Managed Database** | Traditional workloads | RDS, Cloud SQL |
| **NoSQL** | Flexible schema, scale | DynamoDB, Cosmos DB |
| **Data Warehouse** | Analytics | Redshift, BigQuery |
| **Cache** | Performance | ElastiCache, Memorystore |

### Integration Patterns

| Pattern | Use Case | Services |
|---------|----------|----------|
| **Message Queue** | Async communication | SQS, Service Bus |
| **Event Streaming** | Retained partitioned logs | Kafka, Kinesis Data Streams |
| **Event Bus** | Event routing and filtering | EventBridge |
| **API Gateway** | External APIs | API Gateway, APIM |

## Step 3: Multi-Cloud Strategy

| Strategy | Description | When to Use |
|----------|-------------|-------------|
| **Cloud-Agnostic** | Use abstractions | Portability needed |
| **Best-of-Breed** | Pick best per service | Specific requirements |
| **Hybrid** | On-prem + cloud | Compliance, gradual migration |

### Cloud-Agnostic Tools

- **Terraform** — Infrastructure as Code
- **Kubernetes** — Container orchestration
- **Pulumi** — IaC with programming languages
- **Docker** — Containerization

## Step 4: Cost Optimization

### FinOps Practices

1. **Visibility** — Track all costs
2. **Allocation** — Tag resources by team/project
3. **Optimization** — Right-size, reserved instances
4. **Governance** — Budgets, alerts, policies

### Cost Reduction Strategies

| Strategy | Fits when | Effort |
|----------|-----------|--------|
| Right-sizing | Measured use stays far below the size that is paid for | Low |
| Reserved or committed use | The base load is stable and already right-sized | Low |
| Spot instances | The work survives an interruption | Medium |
| Auto-scaling | The load varies and the start is fast enough | Medium |
| Storage tiering | Old data is read rarely | Low |

Do not quote a general percentage for savings. Calculate it from current provider
rates, utilization, workload shape, commitments, egress and reliability impact.

## Examples

- Run a Well-Architected review of an AWS workload before a compliance audit.
- Choose between serverless and containers for a spiky background workload.
- Design a hybrid architecture keeping regulated data on-premises.

## Common Gotchas

- Cloud-agnostic abstractions cost real engineering effort; only pay for portability you actually need.
- Lift-and-shift without re-architecting usually raises costs instead of lowering them.
- Egress fees and cross-AZ traffic are the silent budget killers.
- A landing zone is not secure by default; verify identity boundaries, policy enforcement, logging, recovery and break-glass access.

## Further Reading

- `references/cloud-deep-dive.md` — Questions for a Well-Architected review, migration strategies and security concerns

### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| AWS Well-Architected Framework | Update of November 2026; six pillars, now in one document |
| Google Cloud Well-Architected Framework | Six pillars, with sustainability |

## Cross-skill handoff

Consume workload, residency, recovery and budget constraints before choosing services.
Give arch-devops the regional deployment/identity topology, quotas, promotion boundaries
and operational owner; reconcile failure headroom with arch-resilience and dated costs
with arch-cost. Include control-plane dependencies and testable exit/export assumptions.

## Related Skills

- **arch-migration** - Legacy modernization, strangler fig, rollback strategies
- **arch-devops** - IaC, CI/CD, Kubernetes, and deployment strategies
- **arch-cost** - FinOps practices and cost governance in depth
- **arch-observability** - Logging, metrics, tracing, alerting
- **arch-data** - Data modeling, pipelines, governance
- **arch-perf** - Caching, capacity planning, load testing
