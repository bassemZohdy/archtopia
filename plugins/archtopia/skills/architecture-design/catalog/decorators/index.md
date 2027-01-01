# Decorators

A decorator adds changing information to a CALM model without editing the model, such as a review or a measurement. The files are examples with invented values, not proof of anything. The standard says what each one must hold.

| ID and example | Standard | Use | Related control |
| --- | --- | --- | --- |
| [DEC-001 Decision review](architecture/decision-review.decorator.json) | [Standard](../standards/decorators/architecture/decision-review.decorator.standard.json) | Link a design decision and its current review disposition. | ARC-002 |
| [DEC-002 Cost observation](architecture/cost-observation.decorator.json) | [Standard](../standards/decorators/architecture/cost-observation.decorator.standard.json) | Attribute a measured cost to a workload and reporting period. | ARC-008 |
| [DEC-003 Control review](compliance/control-review.decorator.json) | [Standard](../standards/decorators/compliance/control-review.decorator.standard.json) | Associate a dated control assessment with an evidence reference. | CMP-008 |
| [DEC-004 Exception request](compliance/exception-request.decorator.json) | [Standard](../standards/decorators/compliance/exception-request.decorator.standard.json) | Track a time-bounded request for deviation, not approval. | CMP-008 |
| [DEC-005 Benchmark](performance/benchmark.decorator.json) | [Standard](../standards/decorators/performance/benchmark.decorator.standard.json) | Record measured throughput and percentile latency for a flow. | PERF-001 |
| [DEC-006 Capacity observation](performance/capacity-observation.decorator.json) | [Standard](../standards/decorators/performance/capacity-observation.decorator.standard.json) | Record observed saturation and the measurement interval. | PERF-004 |
| [DEC-007 Support](operational/support.decorator.json) | [Standard](../standards/decorators/operational/support.decorator.standard.json) | Link current runbooks, dashboards and escalation procedures. | OPS-002 |
| [DEC-008 Release record](operational/release-record.decorator.json) | [Standard](../standards/decorators/operational/release-record.decorator.standard.json) | Identify the running release and its rollback record for a specific environment. | OPS-004 |
| [DEC-009 Risk review](security/risk-review.decorator.json) | [Standard](../standards/decorators/security/risk-review.decorator.standard.json) | Associate a threat scenario and mitigation review with a trust boundary. | SEC-015 |
| [DEC-010 Provenance record](security/provenance-record.decorator.json) | [Standard](../standards/decorators/security/provenance-record.decorator.standard.json) | Attach references to artifact provenance and verification results. | SEC-036 |
