# Performance Engineering Deep Dive

This file adds to `../instructions.md`. The terms for service levels, the cache layers, the
kinds of scaling and of load tests stand there and are not repeated here.

**Source:** Google SRE Book, High Performance Browser Networking

## Error Budget Policy

A service level indicator (SLI) is the measured value, such as the success rate or the
latency. The error budget is 1 minus the adopted SLO.

For a time-based availability SLI over exactly 30 days, 0.01% is 4.32 minutes
and 0.05% is 21.6 minutes. A request-based budget is instead a fraction of eligible
requests; it cannot be converted directly to downtime. The policy bands below are
illustrative and need an accountable owner and explicit emergency exceptions.

| Budget Remaining | Action |
|------------------|--------|
| > 50% | Normal development |
| 25-50% | Caution, extra testing |
| < 25% | Feature freeze, reliability focus |
| 0% | Restrict feature releases; permit recovery and authorized emergency/security changes |

## SLI Selection by System Type

| System Type | Key SLIs |
|-------------|----------|
| **User-facing** | Availability, latency, throughput |
| **Storage** | Latency, availability, durability |
| **Big data** | Throughput, end-to-end latency |
| **All systems** | Correctness |

## Cache Strategies

| Strategy | Description | Use Case |
|----------|-------------|----------|
| **Cache-Aside** | App manages cache | General purpose |
| **Write-Through** | Coordinate cache and DB writes | Define failure, invalidation and reader consistency semantics |
| **Write-Behind** | Write to cache, async to DB | High write throughput |
| **Read-Through** | Cache loads on miss | Read-heavy workloads |

## Database Optimization

| Technique | Typical impact | Typical effort |
|-----------|----------------|----------------|
| **Indexing** | High | Low |
| **Query optimization** | High | Medium |
| **Read replicas** | High | Medium |
| **Connection pooling** | Medium | Low |
| **Caching** | High | Medium |
| **Sharding** | High | High |

## Web Budgets

The [Core Web Vitals](https://web.dev/articles/vitals) are LCP, INP and CLS. Their "good"
levels for LCP and INP stand in the budget table of `../instructions.md`. In addition:

| Metric | Example budget | Measurement |
|--------|----------------|-------------|
| **Cumulative Layout Shift** | <= 0.1 at the 75th percentile | Field measurement |
| **First Contentful Paint** | <= 1.8s | Field measurement; Lighthouse for lab checks |

For web responsiveness, use [INP](https://web.dev/articles/inp);
[TTI was removed from Lighthouse 10](https://web.dev/articles/tti).

## Load Test Targets

Illustrative starting points, not universal thresholds. Use workload-specific
targets and representative samples.

| Metric | Example target |
|--------|----------------|
| Throughput | > 1000 req/s |
| Error rate | < 0.1% |
| CPU utilization | < 70% |
| Memory utilization | < 80% |
