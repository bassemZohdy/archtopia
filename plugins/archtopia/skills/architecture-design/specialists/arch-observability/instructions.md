---
name: arch-observability
description: Design observability architecture. Use when designing structured logging, metrics, distributed tracing or continuous profiling with OpenTelemetry, applying RED/USE and Golden Signals, defining SLOs and burn-rate alerts, or establishing telemetry standards.
---

# Observability Architecture

Systematic approach to making systems observable.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Keep standalone tasks
within their requested scope. Use `assets/review-template.md` and record signal definition and semantic-convention version, REQ/SLO mapping, cardinality/privacy/retention budgets, alert owner and runbook verification.
Return evidence-linked proposals and VER plans, not invented approvals or delivery proof.

## Controls from the catalog

The catalog holds controls with an ID, a requirement, checks and a source.
Use them for a design and for a review, so that the advice can be checked.

1. Read `../../catalog/by-skill.md`, the row `arch-observability`. It names the groups and says how many to load.
2. Pick the groups from the journeys, the signals and the failures of this task, not from habit.
3. Open the index of each group. Name the ID, the requirement and what the evidence shows.
4. In a design, tie each control to a signal and to a part of the system. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
5. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
6. When no control fits, write the finding without an ID. Never make up an ID.

The same row names patterns. A pattern is a choice, not a duty. Look only at what the pattern wants to have measured.
When one fits, name its ID, its cost and what has to be verified beyond the diagram.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

```
1. Define Goals → What do we need to know?
2. Instrument → Add telemetry
3. Collect → Aggregate signals
4. Analyze → Understand behavior
5. Alert → Detect issues
6. Respond → Take action
```

## Step 1: Telemetry Signals

| Pillar | Purpose | Data |
|--------|---------|------|
| **Logs** | Discrete events | Application logs |
| **Metrics** | Aggregated measurements | Counters, gauges |
| **Traces** | Request flow | Distributed traces |
| **Profiles** | Code and resource hotspots | CPU, memory and runtime profiles; use when the signal is mature enough for the workload |

### Telemetry contract

Define service name, version, environment, deployment and ownership attributes;
pin the OpenTelemetry semantic-convention version; correlate logs, metrics and
traces with trace/span context; and set cardinality, retention, sampling and
privacy budgets. Never put secrets, raw tokens or unbounded user identifiers in
telemetry labels or attributes.

## Step 2: Logging Architecture

### Log Levels

| Level | When to Use |
|-------|-------------|
| **DEBUG** | Detailed diagnostic info |
| **INFO** | Normal operations |
| **WARN** | Unexpected but handled |
| **ERROR** | Failures requiring attention |
| **FATAL** | System cannot continue |

### Structured Logging

```json
{
  "timestamp": "2024-01-15T10:30:00Z",
  "level": "INFO",
  "service": "order-service",
  "traceId": "abc123",
  "message": "Order created",
  "outcome": "success"
}
```

### Log Aggregation

```
Services → Agent → Pipeline → Storage → Query
```

**Tools:**
- **Collection:** Fluentd, Filebeat, Fluent Bit
- **Pipeline:** Logstash, Vector
- **Storage:** Elasticsearch, Loki, CloudWatch
- **Query:** Kibana, Grafana, CloudWatch Insights

## Step 3: Metrics Architecture

### Metric Types

| Type | Description | Example |
|------|-------------|---------|
| **Counter** | Monotonically increasing | Request count |
| **Gauge** | Can go up/down | Temperature |
| **Histogram** | Distribution of values | Response time |
| **Summary** | Pre-calculated quantiles | p95 latency |

Instrument the telemetry pipeline itself: queue saturation, dropped signals,
export failures and stale/no-data alerts. Define bounded buffering and shedding
so telemetry backpressure cannot exhaust the application or silently erase evidence.

### RED Method

| Metric | Description |
|--------|-------------|
| **Rate** | Requests per second |
| **Errors** | Errors per second |
| **Duration** | Request latency |

### USE Method

| Metric | Description |
|--------|-------------|
| **Utilization** | % resource in use |
| **Saturation** | Queue depth |
| **Errors** | Error count |

### Metrics Collection

```
Services → Exporter → Scraper → Storage → Dashboard
```

**Tools:**
- **Export:** Prometheus client, StatsD
- **Scrape:** Prometheus, Datadog Agent
- **Storage:** Prometheus, InfluxDB, CloudWatch
- **Visualize:** Grafana, Datadog, CloudWatch

## Step 4: Distributed Tracing

### Trace Structure

```
Trace (abc123)
├── Span 1: API Gateway (100ms)
│   ├── Span 2: Auth Service (20ms)
│   └── Span 3: Order Service (80ms)
│       ├── Span 4: Database Query (30ms)
│       └── Span 5: Payment Service (40ms)
```

### Sampling Strategies

| Strategy | Description | Use Case |
|----------|-------------|----------|
| **Always** | Sample all | Debugging |
| **Never** | Sample none | Explicitly disabled tracing; high volume alone does not justify losing all traces |
| **Probability** | Random % | General |
| **Rate Limit** | Max per second | Cost control |

### OpenTelemetry

Standard for traces, metrics, logs:

```python
from opentelemetry import metrics, trace

tracer = trace.get_tracer("order-service")

with tracer.start_as_current_span("process_order") as span:
    span.set_attribute("order.id", order_id)
    # Process order

meter = metrics.get_meter("order-service")
counter = meter.create_counter("requests")
counter.add(1, {"method": "GET"})
```

Prefer a collector-based pipeline when routing, redaction, sampling or backend
fan-out is required. Treat OpenTelemetry profiles as an optional emerging signal,
not a replacement for the core logs/metrics/traces contract.

## Step 5: Alerting

### Alert Design

| Level | Response Time | Example |
|-------|---------------|---------|
| **Critical** | Immediate | Service down |
| **High** | < 1 hour | Error rate spike |
| **Medium** | < 4 hours | High latency |
| **Low** | Next day | Warning threshold |

### Alert Rules

```
IF error_budget_burn_rate breaches the service policy THEN page
IF user-facing latency SLO burn persists beyond the policy window THEN alert
IF saturation threatens the service's recovery target THEN alert
```

Thresholds are examples only. Derive them from user-facing SLIs, SLOs, error
budgets and recovery objectives; pair every page with a runbook and owner.

### On-Call Best Practices

- Runbooks for every alert
- Escalation policies
- Post-incident reviews
- Alert fatigue reduction

## Step 6: Dashboards

### Service Dashboard

```
┌─────────────────────────────────────────────┐
│  Service: order-service                     │
├─────────────────────────────────────────────┤
│  Requests    │  Errors      │  Latency     │
│  1.2k/s      │  0.1%        │  p95: 120ms  │
├──────────────┼──────────────┼──────────────┤
│  [Chart]     │  [Chart]     │  [Chart]     │
└─────────────────────────────────────────────┘
```

### Golden Signals

| Signal | What to Measure |
|--------|-----------------|
| **Latency** | Time to serve request |
| **Traffic** | Demand on system |
| **Errors** | Failure rate |
| **Saturation** | Demand beyond the capacity: queue depth, run-queue length, throttling, waiting time |

## Examples

- Design an OpenTelemetry rollout across a dozen services with trace propagation.
- Define RED-method dashboards and alert thresholds for a payment service.
- Cut log volume costs with sampling without losing incident forensics.

## Common Gotchas

- Alert on symptoms users feel (SLO burn), not on every internal metric - alert fatigue kills response.
- Logs without trace/correlation IDs make distributed debugging archaeology.
- Unbounded label cardinality (user IDs in metric labels) melts time-series databases.
- A dashboard with no SLO, owner or runbook is a report, not an operational control.

## Further Reading

The Google SRE books describe the golden signals, SLOs and alerts on the burn rate.

Use the [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/specs/semconv/)
with a pinned version. Treat [OpenTelemetry profiles](https://opentelemetry.io/docs/concepts/signals/profiles/)
as an emerging optional signal whose maturity and backend support must be
verified for the workload.

### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| OpenTelemetry semantic conventions | 1.46.0, December 2026 |
| OpenTelemetry profiles | Alpha; not for critical production workloads |

## Cross-skill handoff

Consume user journeys and failure/latency objectives from arch-perf and arch-resilience.
Define each SLI numerator, denominator, window and exclusions before dashboards. Give
arch-devops release signals and arch-test telemetry-loss scenarios. Do not average per-
instance percentiles; use aggregatable histograms, budget cardinality and distinguish
application failure from missing telemetry.

## Related Skills

- **arch-resilience** - Failures observability must surface
- **arch-perf** - SLOs the dashboards track
- **arch-devops** - Deployment health and pipeline integration
