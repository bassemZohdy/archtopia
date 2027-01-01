---
name: arch-cost
description: Optimize cloud costs and design FinOps architecture. Use when modeling workload cost, measuring unit economics, implementing FinOps practices, right-sizing resources, managing commitments and anomalies, or establishing cost governance and budgets.
---

# Cost Optimization Architecture

Systematic approach to cost management and optimization.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Keep standalone tasks
within their requested scope. Use `assets/review-template.md` and record currency and time horizon, dated rate sources, demand/commitment assumptions, unit economics, forecast uncertainty and approval threshold.
Return evidence-linked proposals and VER plans, not invented approvals or delivery proof.

## Controls from the catalog

The catalog holds one control about cost, with an ID, a requirement, checks and a source.

1. Read `../../catalog/by-skill.md`, the row `arch-cost`. It names the control and its group.
2. Open the index of that group and read only this control.
3. In a design, tie it to the cost driver that it concerns. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
4. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
5. Write every other finding without an ID. Never make up an ID.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

Compare alternatives over the same workload, service level, currency and horizon.
Include migration, operations and exit costs. Do not add overlapping savings
percentages or mistake a budget alert for an enforced spending cap.

```
1. Understand Costs → Where is money spent?
2. Allocate Costs → Tag resources by team/project
3. Optimize → Right-size, reserved instances
4. Monitor → Track spending trends
5. Govern → Budgets, alerts, policies
6. Report → Cost visibility to stakeholders
```

## Step 1: FinOps Framework

### FinOps Principles

1. **Teams need to collaborate** - Engineering, finance, business work together
2. **Business value drives technology decisions** - Cost/quality trade-offs
3. **Everyone takes ownership** - Cost awareness at all levels
4. **FinOps data should be accessible, timely, and accurate** - Visibility when it is needed
5. **FinOps should be enabled centrally** - Coordinated approach
6. **Use the variable-cost model deliberately** - Match commitments, licensing, consumption and elasticity to actual demand

The short names follow the framework in our words. Quote the exact wording from the
[principles page](https://www.finops.org/framework/principles/).

### FinOps Domains

| Domain | Activities |
|-------|------------|
| **Understand usage and cost** | Visibility, allocation, forecasting and benchmarking |
| **Quantify business value** | Unit economics, value metrics and trade-offs |
| **Optimize usage and cost** | Right-sizing, commitments, architecture and waste reduction |
| **Manage practice** | Policies, accountability, automation and continuous improvement |

## Step 2: Cost Allocation

Apply the Inform, Optimize and Operate phases across these domains; phases and
domains are different dimensions. Use `references/finops-reference.md` and pin
the adopted [FinOps Framework](https://www.finops.org/framework/) revision.

### Tagging Strategy

| Tag | Purpose | Example |
|-----|---------|---------|
| **Team** | Owning team | backend, frontend |
| **Project** | Initiative | feature-x, refactor-y |
| **Environment** | Deployment stage | dev, staging, prod |
| **Cost Center** | Financial tracking | engineering, marketing |

Normalize billing data from multiple providers with the
[FOCUS specification](https://focus.finops.org/) (FinOps Open Cost and Usage
Specification; 1.5 was ratified in December 2026). Pin the adopted version and verify
each provider's export conformance before comparing costs across sources.

### Cost Allocation Methods

| Method | Description |
|--------|-------------|
| **Tag-Based** | Allocate by resource tags |
| **Account-Based** | Separate accounts per team |
| **Service-Based** | Allocate by service consumption |

## Step 3: Optimization Strategies

### Compute Optimization

| Strategy | Fits when | Effort |
|----------|-----------|--------|
| **Right-sizing** | Measured use stays far below the size that is paid for | Low |
| **Reserved Instances** | The base load is stable and already right-sized | Low |
| **Spot Instances** | The work survives an interruption | Medium |
| **Auto-scaling** | The load varies and the start is fast enough | Medium |
| **Serverless** | The load is uneven or often zero | High |

### Storage Optimization

| Strategy | Fits when | Effort |
|----------|-----------|--------|
| **Tiering** | Old data is read rarely | Low |
| **Compression** | The data compresses well and the extra work is small | Medium |
| **Deduplication** | The same content is stored many times | Medium |
| **Lifecycle Policies** | Data has an agreed end | Low |

### Database Optimization

| Strategy | Fits when | Effort |
|----------|-----------|--------|
| **Reserved Capacity** | The base load is stable | Low |
| **Right-sizing** | Measured use stays far below the size that is paid for | Low |
| **Read Replicas** | Reads limit the performance; this adds cost | Medium |
| **Caching** | The same reads repeat and may be a little old | Medium |

Do not quote a general percentage for savings. Calculate it, and measure before/after cost
and service impact using provider-specific rates, workload shape, utilization,
commitment risk and egress. Prefer cost per business outcome (for example,
transaction, tenant or inference request) over spend alone.

## Step 4: Cost Monitoring

### Key Metrics

| Metric | Description |
|--------|-------------|
| **Total Cost** | Overall spending |
| **Cost per User** | Efficiency metric |
| **Cost per Transaction** | Business metric |
| **Cost Trend** | Month-over-month change |
| **Budget Variance** | Actual vs budgeted |

### Cost Anomaly Detection

| Pattern | Action |
|---------|--------|
| **Sudden spike** | Investigate immediately |
| **Gradual increase** | Review optimization |
| **Seasonal pattern** | Plan for peaks |
| **New resource** | Verify necessity |

Track forecast error, commitment utilization, idle spend, egress and cost
anomalies. Make ownership and remediation time explicit for every alert.

## Step 5: Cost Governance

### Budget Management

| Level | Action |
|-------|--------|
| **Budget set** | Define monthly/quarterly budgets |
| **Alerts** | 50%, 80%, 100% thresholds |
| **Reviews** | Weekly cost reviews |
| **Optimization** | Monthly optimization sprints |

### Cost Review Process

1. **Weekly**: Team-level cost review
2. **Monthly**: Department-level analysis
3. **Quarterly**: Strategic optimization planning
4. **Annual**: Budget planning and forecasting

## Step 6: Cost Reporting

### Dashboard Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Monthly spend | [Budget] | [Actual] |
| Cost per user | [Target] | [Actual] |
| Optimization savings | [Target] | [Actual] |
| Waste reduction | [Target] | [Actual] |

## Examples

- Build a tagging and allocation model so each team sees its own cloud spend.
- Cut compute cost with right-sizing plus reserved instances for steady load.
- Set budget alerts and anomaly detection before a usage-based launch.

## Common Gotchas

- Reserved capacity bought before right-sizing locks in the waste.
- Untagged resources make allocation guesswork; enforce tags at provision time via IaC.
- Optimizing unit cost while ignoring cost-per-transaction can hide real efficiency losses.
- Buying a commitment before workload and utilization are stable can turn a saving into stranded capacity.

## Further Reading

- `references/finops-reference.md` — Phases, capabilities, personas and maturity

The [FinOps Framework](https://www.finops.org/framework/) is a living reference;
pin the version used by the organization and record the business-value metric
that justifies each optimization.

### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| FinOps Framework | Update of March 2026 |
| FOCUS | 1.5, ratified in December 2026 |

## Cross-skill handoff

Consume demand ranges, failure headroom and deployment topology from arch-perf, arch-resilience and arch-cloud. Model low/base/high demand, idle capacity, replication,
egress, licensing, support, observability and staff effort over one stated horizon.
Return unit economics and sensitivity to arch-decision; do not approve savings that
invalidate recovery or latency targets.

## Related Skills

- **arch-cloud** - Provider services and Well-Architected cost pillar
- **arch-devops** - IaC enforcement of tagging and budgets
- **arch-ai** - Inference spend budgeting
