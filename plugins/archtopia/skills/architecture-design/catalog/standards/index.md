# Standards

A standard says which information a part of a CALM model holds, not whether the system behaves well. They are optional profiles of this catalog, not rules of FINOS. Use one when the design needs that information.

| ID | Applies to a | Use | Related control |
| --- | --- | --- | --- |
| [STD-001 Ownership](architecture/ownership.standard.json) | Node | Identify the team and capability accountable for a component. | ARC-003 |
| [STD-002 Contract](architecture/contract.standard.json) | Relationship | Declare a versioned interaction contract and its compatibility policy. | ARC-004 |
| [STD-003 Classification](compliance/classification.standard.json) | Node | Classify the most sensitive data processed and name its handling policy. | CMP-002 |
| [STD-004 Processing purpose](compliance/processing-purpose.standard.json) | Relationship | Record the authorized purpose and data categories for a transfer. | CMP-003 |
| [STD-005 Latency budget](performance/latency-budget.standard.json) | Relationship | Set a percentile latency target for a call and define the measurement window. | PERF-001 |
| [STD-006 Capacity target](performance/capacity-target.standard.json) | Node | Specify sustained completion rate, concurrency and duration for a workload. | PERF-002 |
| [STD-007 Availability objective](operational/availability-objective.standard.json) | Node | Define the eligible events, success threshold and evaluation period. | OPS-001 |
| [STD-008 Recovery objective](operational/recovery-objective.standard.json) | Node | Set maximum recovery duration and tolerable data loss in minutes. | OPS-009 |
| [STD-009 Workload identity](security/workload-identity.standard.json) | Node | Identify the workload principal and credential policy without embedding secrets. | SEC-002 |
| [STD-010 Channel protection](security/channel-protection.standard.json) | Relationship | Declare transport protection and peer identity checks for a connection. | SEC-015 |
| [STD-011 Data lifecycle](compliance/data-lifecycle.standard.json) | Node | Declare where a component may store data, how long it keeps it and how it disposes of it. | SEC-013 |
| [STD-012 Model endpoint](security/model-endpoint.standard.json) | Node | Identify the approved provider, model and version behind an inference endpoint. | SEC-017 |
