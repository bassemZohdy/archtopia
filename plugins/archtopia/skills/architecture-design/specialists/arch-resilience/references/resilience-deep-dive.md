# Resilience Engineering Deep Dive

This file adds to `../instructions.md`. The patterns, their states, the kinds of timeout and
the game day checklist stand there. This file has formulas and starting points.

Derive timeouts, retry limits and queue sizes from the end-to-end deadline,
dependency latency and load tests. Use one retry owner and bounded full jitter;
retry only transient failures with safe operation semantics. An unknown write
outcome requires idempotency or reconciliation, not a blind retry. Agree blast
radius, abort conditions and recovery before a chaos experiment.

**Source:** Google SRE, Release It!, Netflix Hystrix (historical; in maintenance mode since 2018, so use its concepts rather than adopting it)

## Illustrative starting points

These numbers are not defaults. Replace them with measured values.

| Pattern | Setting | Starting point | Meaning |
|---------|---------|----------------|---------|
| Circuit breaker | Failure threshold | 5 failures / 60s | Trip after failures |
| Circuit breaker | Open duration | 30s | Time before half-open |
| Circuit breaker | Half-open calls | 3 | Calls to test recovery |
| Bulkhead | Max concurrent | 10-20 | Per dependency |
| Bulkhead | Queue size | 5-10 | Waiting requests |
| Bulkhead | Timeout | 5s | Queue wait limit |
| Timeout | Connection | 2-5s | Establish connection |
| Timeout | Read | 5-30s | Wait for response |
| Timeout | Total | 10-60s | End-to-end limit |

## Retry formulas

| Strategy | Formula |
|----------|---------|
| Fixed | delay = constant |
| Exponential | delay = base × 2^attempt |
| Exponential + jitter | delay = uniform(0, min(cap, base × 2^attempt)) |

## Chaos Engineering Principles

1. **Build hypothesis** - Define steady state
2. **Introduce real-world events** - Network latency, service failures
3. **Observe deviations** - Monitor system behavior
4. **Fix weaknesses** - Address issues found
5. **Automate** - Run experiments continuously
