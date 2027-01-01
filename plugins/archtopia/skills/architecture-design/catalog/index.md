# Catalog index

Every control, pattern, standard and decorator, with its ID. Choose here, then open the index of a group for the requirements, checks and sources. Load at most three groups for one task.

- **Which control applies** depends on the system. The priority only gives the order of the review, and a P3 control is not optional.
- **P1:** before committing to a design. **P2:** before production. **P3:** plan it in the design, verify it before the growth, change or retirement that it is about.
- Law, safety and critical targets come before these priorities. Raise a control when its case needs it, and write down why.

## Controls

### Architecture

[controls/architecture/index.md](controls/architecture/index.md)

- P1: ARC-001 Quality scenarios; ARC-003 Component boundaries; ARC-005 Data authority; ARC-007 Distributed transaction integrity; ARC-012 Request idempotency; ARC-013 Concurrent update safety; ARC-014 Committed event publication
- P2: ARC-002 Decision records; ARC-004 Interface compatibility; ARC-006 Reliable message processing; ARC-008 Cost accountability; ARC-009 Architecture conformance; ARC-015 Cache consistency; ARC-016 Asynchronous operation status; ARC-017 Bounded work queues; ARC-018 Persistent schema evolution
- P3: ARC-010 Dependency exit planning; ARC-011 Lifecycle and retirement

### Compliance

[controls/compliance/index.md](controls/compliance/index.md)

- P1: CMP-001 Obligation mapping; CMP-002 Data classification; CMP-003 Processing purpose; CMP-004 Third-party assurance; CMP-009 Privacy impact review
- P2: CMP-005 Individual rights requests; CMP-006 Preservation holds; CMP-007 Notification obligations; CMP-008 Evidence and exceptions; CMP-010 Privacy notice accuracy; CMP-011 Personal information accuracy; CMP-012 Audit time integrity

### Performance

[controls/performance/index.md](controls/performance/index.md)

- P1: PERF-001 Response time
- P2: PERF-002 Sustained throughput; PERF-003 Processing freshness; PERF-004 Elasticity and saturation; PERF-005 Shared resource fairness; PERF-008 Performance regression; PERF-009 Remote call amplification; PERF-010 Payload efficiency; PERF-011 Blocking resource contention
- P3: PERF-006 Data growth; PERF-007 Endurance; PERF-012 Database processing headroom

### Operational

[controls/operational/index.md](controls/operational/index.md)

- P1: OPS-001 Service reliability objectives; OPS-007 Dependency failure isolation; OPS-009 Disaster recovery
- P2: OPS-002 Actionable monitoring; OPS-003 Production readiness; OPS-004 Safe deployment; OPS-005 Configuration drift; OPS-006 Maintenance lifecycle; OPS-008 Graceful shutdown; OPS-010 Distributed trace correlation; OPS-011 Service health signaling; OPS-012 Overload protection; OPS-013 Scheduled work continuity; OPS-014 Incident learning

### Security: identity and access

[controls/security/identity-access/index.md](controls/security/identity-access/index.md)

- P1: SEC-001 Privileged authentication; SEC-002 Service identity; SEC-003 Delegated authorization; SEC-004 Operation-level permissions; SEC-005 Session isolation

### Security: capabilities and transactions

[controls/security/capability-governance/index.md](controls/security/capability-governance/index.md)

- P1: SEC-006 Capability onboarding; SEC-007 Capability allowlisting; SEC-008 High-risk operations; SEC-009 Transaction confirmation; SEC-010 Transaction outcome integrity

### Security: data and secrets

[controls/security/data-protection/index.md](controls/security/data-protection/index.md)

- P1: SEC-011 Workload secret management; SEC-012 Sensitive data minimization; SEC-013 Data location and lifecycle; SEC-014 Stored data protection

### Security: communications and provider boundaries

[controls/security/communications/index.md](controls/security/communications/index.md)

- P1: SEC-015 Transport protection; SEC-017 Model provider restrictions
- P2: SEC-016 Real-time communications security

### Security: model inputs and outputs

[controls/security/model-safety/index.md](controls/security/model-safety/index.md)

- P1: SEC-019 Untrusted model inputs; SEC-021 Safe output handling
- P2: SEC-018 Scope restrictions; SEC-020 Content safety; SEC-022 Grounded responses

### Security: retrieval and persistent memory

[controls/security/knowledge-memory/index.md](controls/security/knowledge-memory/index.md)

- P1: SEC-024 Retrieval and cache authorization
- P2: SEC-023 Knowledge ingestion integrity; SEC-025 Persistent memory integrity

### Security: execution limits and isolation

[controls/security/execution-safety/index.md](controls/security/execution-safety/index.md)

- P1: SEC-026 Tool execution isolation; SEC-028 Bounded execution; SEC-030 Secure failure; SEC-031 Emergency suspension
- P2: SEC-027 Abuse prevention; SEC-029 Cumulative resource budgets

### Security: monitoring and incident response

[controls/security/monitoring-response/index.md](controls/security/monitoring-response/index.md)

- P2: SEC-032 Telemetry minimization; SEC-033 Audit record protection; SEC-034 Security monitoring; SEC-035 Incident response readiness

### Security: release and supply chain

[controls/security/release-assurance/index.md](controls/security/release-assurance/index.md)

- P2: SEC-036 Component provenance; SEC-037 Production change control; SEC-038 Security regression assurance

### Security: availability and recovery

[controls/security/availability-recovery/index.md](controls/security/availability-recovery/index.md)

- P2: SEC-039 Capacity and availability assurance; SEC-040 Backup and restoration

### Security: platform access and isolation

[controls/security/platform-protection/index.md](controls/security/platform-protection/index.md)

- P1: SEC-042 Separation of duties; SEC-043 Network boundary enforcement; SEC-044 Shared resource isolation
- P2: SEC-041 Account lifecycle; SEC-045 Minimal runtime functionality

### Security: application and vulnerability assurance

[controls/security/application-assurance/index.md](controls/security/application-assurance/index.md)

- P1: SEC-046 Application input validation; SEC-048 Threat modeling
- P2: SEC-047 Vulnerability remediation

## Patterns

### Application structure

[patterns/structure/index.md](patterns/structure/index.md)

- PAT-001 Three-tier: Web presentation, business operations and persistence have distinct responsibilities.
- PAT-002 Ports and adapters: Domain behavior must run independently of delivery or storage technology.
- PAT-003 Pipes and filters: Processing stages can be independently replaced or reused.

### Integration and evolution

[patterns/integration/index.md](patterns/integration/index.md)

- PAT-004 Gateway routing: One endpoint selects a backend for each request.
- PAT-005 Gateway aggregation: One client response requires data from multiple APIs.
- PAT-006 Anti-corruption layer: An external model conflicts with local business semantics.
- PAT-007 Strangler Fig: Replace a legacy capability incrementally behind a stable entry point.
- PAT-008 Asynchronous request-reply: Work exceeds the interactive request deadline and clients can poll.
- PAT-023 Backends for frontends: Client types need different response shapes, release cycles or limits.

### Messaging

[patterns/messaging/index.md](patterns/messaging/index.md)

- PAT-009 Queue-based load leveling: Short demand spikes exceed processing capacity.
- PAT-010 Competing consumers: Independent work items can be distributed across workers.
- PAT-011 Publish-subscribe: Several independent subscribers need the same fact.
- PAT-012 Transactional outbox: A local update and its publication intent must commit together.
- PAT-013 Orchestrated saga: A workflow spans local transactions with compensating actions.
- PAT-021 Idempotent consumer: Redelivered messages must not repeat a business effect.
- PAT-022 Claim check: Payloads are too large or sensitive to travel through the message channel.

### Data and consistency

[patterns/data/index.md](patterns/data/index.md)

- PAT-014 Cache-aside: Repeated reads justify caching and bounded staleness is acceptable.
- PAT-015 CQRS: Commands and queries need different models. This variant projects to a separate read store.
- PAT-016 Event sourcing: Reconstructing state from business history is essential.
- PAT-017 Sharding: A single store cannot meet measured capacity requirements and a partition key exists.

### Resilience and operations

[patterns/resilience/index.md](patterns/resilience/index.md)

- PAT-018 Circuit breaker: Persistent failures make repeated calls counterproductive.
- PAT-019 Bulkhead: One blocked dependency must not exhaust capacity for another.
- PAT-020 Health endpoint monitoring: A monitor must distinguish routing readiness from process failure.

### AI and agents

[patterns/ai/index.md](patterns/ai/index.md)

- PAT-024 Retrieval-augmented generation: Answers must rest on approved content that the model was not trained on.
- PAT-025 Model gateway: Several applications need consistent limits, routing and records for model calls.
- PAT-026 Mediated tool execution: A model proposes actions that affect real systems.

## Standards and decorators

Only for CALM files: [standards](standards/index.md) for parts of a model, [decorators](decorators/index.md) for information that changes.

- STD-001 Ownership; STD-002 Contract; STD-003 Classification; STD-004 Processing purpose; STD-005 Latency budget; STD-006 Capacity target; STD-007 Availability objective; STD-008 Recovery objective; STD-009 Workload identity; STD-010 Channel protection; STD-011 Data lifecycle; STD-012 Model endpoint
- DEC-001 Decision review; DEC-002 Cost observation; DEC-003 Control review; DEC-004 Exception request; DEC-005 Benchmark; DEC-006 Capacity observation; DEC-007 Support; DEC-008 Release record; DEC-009 Risk review; DEC-010 Provenance record

## How to cite

Name the ID and the version of the Archtopia plugin in each finding, and say so when the group index marks a control as an own rule.
