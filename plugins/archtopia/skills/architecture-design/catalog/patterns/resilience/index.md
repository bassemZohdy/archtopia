# Resilience and operations

**How should failures be contained?** A deadline and clear error may be enough for a noncritical dependency.

Each pattern describes one variant of a small structure. A diagram cannot show that it works, so do the check too.

| ID | Use when | Cost or limitation | Verify beyond the diagram | Related controls | Reference |
| --- | --- | --- | --- | --- | --- |
| [PAT-018 Circuit breaker](circuit-breaker.pattern.json) | Persistent failures make repeated calls counterproductive. | Thresholds can suppress useful requests; the breaker may be an in-process policy. | Exercise closed, open and half-open states and bound recovery probes. | OPS-007, SEC-028 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) |
| [PAT-019 Bulkhead](bulkhead.pattern.json) | One blocked dependency must not exhaust capacity for another. | Dedicated pools can leave capacity idle. | Saturate one pool and measure throughput and wait time on the unaffected path. | OPS-007, PERF-005 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) |
| [PAT-020 Health endpoint monitoring](health-endpoint.pattern.json) | A monitor must distinguish routing readiness from process failure. | Deep checks can amplify outages or reveal sensitive details. | Disable a dependency and confirm traffic drains without a restart loop or diagnostic disclosure. | OPS-011, OPS-002 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) |
