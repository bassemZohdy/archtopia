---
name: arch-perf
description: Engineer performance and plan capacity. Use when designing for performance, analyzing bottlenecks, planning capacity, defining SLAs/SLOs, designing caching strategies, or conducting load testing.
---

# Performance Engineering

Systematic approach to designing and validating performant systems.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Keep standalone tasks
within their requested scope. Use `assets/review-template.md` and record stimulus/environment/response/threshold scenarios, workload and dataset revisions, measured percentiles, uncertainty and benchmark owner.
Return evidence-linked proposals and VER plans, not invented approvals or delivery proof.

## Controls from the catalog

The catalog holds controls with an ID, a requirement, checks and a source.
Use them for a design and for a review, so that the advice can be checked.

1. Read `../../catalog/by-skill.md`, the row `arch-perf`. It names the groups and says how many to load.
2. Pick the groups from the journeys, the load and the limits of this task, not from habit.
3. Open the index of each group. Name the ID, the requirement and what the evidence shows.
4. In a design, tie each control to a measurable goal and to a part of the system. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
5. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
6. When no control fits, write the finding without an ID. Never make up an ID.

The same row names patterns. A pattern is a choice, not a duty. A measured bottleneck decides, not an expected one.
When one fits, name its ID, its cost and what has to be verified beyond the diagram.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

```
1. Define Requirements → What performance do we need?
2. Profile Baseline → Where are we now?
3. Identify Bottlenecks → What's limiting performance?
4. Design Solutions → How to improve?
5. Validate → Does it meet requirements?
6. Monitor → Continuously track performance
```

## Step 1: Define Performance Requirements

The examples below illustrate measurable forms, not default targets. Derive
actual thresholds from user needs, workload shape and an approved SLO.

| Metric | Description | Example |
|--------|-------------|---------|
| **Latency** | Time for single request | p95 < 200ms |
| **Throughput** | Requests per time unit | 1000 req/s |
| **Concurrency** | Simultaneous users | 10,000 users |
| **Availability** | Uptime percentage | 99.9% |
| **Scalability** | Handle growth | 10x in 6 months |

### SLA/SLO/Error Budget

| Term | Definition | Example |
|------|------------|---------|
| **SLA** | Contractual commitment | 99.9% uptime |
| **SLO** | Internal target | 99.95% uptime |
| **Error Budget** | Allowed bad events or time in a stated window | 0.05% = 21.6 minutes in a 30-day time-based window |

For a request-based SLO, use failed/eligible requests; do not convert its budget
to downtime minutes without a justified traffic model.

## Step 2: Performance Patterns

### Caching

| Layer | Tool | Use Case |
|-------|------|----------|
| **Browser** | Cache-Control headers | Static assets |
| **CDN** | CloudFront, Cloudflare | Global static content |
| **Application** | Redis, Memcached | Session, queries |
| **Database** | Query cache, materialized views | Frequent queries |

### Async Processing

| Pattern | Use Case | Example |
|---------|----------|---------|
| **Message Queue** | Decouple producers/consumers | Order processing |
| **Event Streaming** | High-volume events | Clickstream |
| **Background Jobs** | Long-running tasks | Email sending |
| **CQRS** | Separate read/write | Reporting |

### Connection Management

- Connection pooling (database, HTTP)
- Keep-alive connections
- Connection limits and timeouts
- Circuit breakers for downstream

### Database Optimization

- Indexing strategy
- Query optimization
- Read replicas
- Sharding for scale
- Connection pooling

## Step 3: Capacity Planning

### Sizing Formula

```
Required Capacity = Peak Load × (1 + Safety Margin)
Safety Margin = 20-50% depending on criticality
```

Replace the illustrative margin with a workload model that includes peak shape,
arrival rate, service time, concurrency, saturation, dependency limits, failure
headroom and cost. Validate it with production-like load and tail-latency data.

### Scaling Strategies

| Strategy | When | Pros | Cons |
|----------|------|------|------|
| **Vertical** | Single resource bound | Simple | Limited, downtime |
| **Horizontal** | Partitionable work | More capacity if bottlenecks permit | Coordination and shared limits prevent guaranteed linear scaling |
| **Auto-scaling** | Variable load | Cost-efficient | Cold start latency |

## Step 4: Load Testing

### Test Types

| Type | Purpose | Duration |
|------|---------|----------|
| **Load** | Expected traffic | 30-60 min |
| **Stress** | Beyond capacity | Until failure |
| **Spike** | Sudden bursts | Minutes |
| **Soak** | Sustained load | Hours/days |

### Metrics to Capture

- Response time (p50, p95, p99)
- Throughput (req/s)
- Error rate
- CPU/Memory utilization
- Database connections
- Queue depth

### Tools

- **k6** — Developer-centric load testing
- **JMeter** — Enterprise load testing
- **Locust** — Python-based load testing
- **Gatling** — Scala-based performance testing

## Step 5: Performance Budgets

| Resource | Example budget | Measurement |
|----------|----------------|-------------|
| **Largest Contentful Paint** | <= 2.5s at p75 | Field data (RUM); Lighthouse for lab checks |
| **Interaction to Next Paint** | <= 200ms at p75 | Field data (RUM) |
| **API Response** | < 200ms p95 | APM |
| **Database Query** | < 50ms | Query analyzer |
| **JavaScript Bundle** | < 200KB compressed | Bundler report |

Budgets are hypotheses until tied to a user journey, device/network class and
business SLO. Keep p50, p95 and p99 visible and record the measurement method.

## Examples

- Define SLOs and an error budget for a checkout API, then design the caching strategy to meet them.
- Plan capacity for a 10x traffic spike during a product launch.
- Diagnose p99 latency spikes caused by connection pool exhaustion.

## Common Gotchas

- Averages hide tail latency; always look at p95/p99, not means.
- Caching without an invalidation strategy trades a latency bug for a correctness bug.
- Load tests against staging with production-unlike data give false confidence.

## Further Reading

- `references/performance-deep-dive.md` — Error budget policy, choice of SLIs, cache strategies, database techniques and more budgets

### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| Core Web Vitals, "good" at the 75th percentile | LCP 2.5 s, INP 200 ms, CLS 0.1 |
| First Contentful Paint, "good" | 1.8 s |

## Cross-skill handoff

Consume journey-level latency and throughput goals with data sizes, tenant skew and
arrival patterns. Separate active requests from registered users; use concurrency =
throughput × mean time only for a stable system and consistent boundaries. Give arch-resilience saturation/failure headroom and arch-cost a measured capacity curve. Report
offered versus achieved load, tail latency and errors; avoid coordinated omission in
load generation.

## Related Skills

- **arch-resilience** - Timeouts and circuit breakers that bound latency
- **arch-observability** - Measuring latency, throughput, and saturation
- **arch-cost** - Trading performance headroom against spend
