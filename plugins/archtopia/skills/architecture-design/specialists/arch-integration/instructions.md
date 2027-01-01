---
name: arch-integration
description: Design system integration architecture. Use when designing service mesh, API gateway patterns, ESB integration, system-to-system communication, or establishing integration standards.
---

# Integration Architecture

Systematic approach to designing system integrations.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Keep standalone tasks
within their requested scope. Use `assets/review-template.md` and record system/contract revisions, producer/consumer ownership, data authority, failure/ordering semantics and cross-team review.
Return evidence-linked proposals and VER plans, not invented approvals or delivery proof.

## Controls from the catalog

The catalog holds controls with an ID, a requirement, checks and a source.
Use them for a design and for a review, so that the advice can be checked.

1. Read `../../catalog/by-skill.md`, the row `arch-integration`. It names the groups and says how many to load.
2. Pick the groups from the partners, the trust boundaries and the failures of this task, not from habit.
3. Open the index of each group. Name the ID, the requirement and what the evidence shows.
4. In a design, tie each control to a connection between two systems. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
5. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
6. When no control fits, write the finding without an ID. Never make up an ID.

The same row names patterns. A pattern is a choice, not a duty. The owner of the other side, its contract and its failures decide.
When one fits, name its ID, its cost and what has to be verified beyond the diagram.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

```
1. Identify Systems → What needs to connect?
2. Choose Pattern → Sync vs async, direct vs mediated
3. Design Contracts → API specifications, schemas
4. Implement Integration → Gateways, bridges, adapters
5. Monitor → Track flow health, latency
6. Govern → Versioning, deprecation, standards
```

## Step 1: Integration Patterns

### Synchronous Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Request/Reply** | Direct call and response | Real-time queries |
| **API Gateway** | Central entry point | External APIs |
| **Service Mesh** | Infrastructure-level communication | Microservices |
| **Façade** | Unified interface to subsystems | Legacy integration |

### Asynchronous Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Message Queue** | Point-to-point messaging | Task distribution |
| **Pub/Sub** | Topic-based messaging | Event broadcasting |
| **Event Streaming** | Event log ordered within a declared key/partition | Replayable event processing |
| **Saga** | Local transactions with compensation | Multi-service operations without global atomicity |

### Mediation Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Content-Based Router** | Route by message content | Multi-consumer |
| **Message Translator** | Convert message format | Protocol bridging |
| **Message Filter** | Selectively process messages | Filtering |
| **Aggregator** | Combine multiple messages | Response aggregation |

## Step 2: API Gateway

### Responsibilities

| Responsibility | Description |
|----------------|-------------|
| **Routing** | Direct requests to services |
| **Authentication** | Verify identity |
| **Rate Limiting** | Control request volume |
| **Load Balancing** | Distribute traffic |
| **Caching** | Reduce latency |
| **Logging** | Track requests |

### Gateway Patterns

| Pattern | Description |
|---------|-------------|
| **Single Gateway** | One entry point for all |
| **Gateway per Domain** | Separate gateways per bounded context |
| **Backend for Frontend** | Gateway per client type |

## Step 3: Service Mesh

### Components

| Component | Description |
|-----------|-------------|
| **Data Plane** | Proxies handle traffic; placement can be sidecar or shared/ambient |
| **Control Plane** | Manages proxy configuration |

### Service Mesh Features

| Feature | Description |
|---------|-------------|
| **Traffic Management** | Routing, load balancing, retries |
| **Security** | mTLS, authorization |
| **Observability** | Metrics, tracing, logging |
| **Resilience** | Circuit breaking, timeouts |

### Tools

| Tool | Description |
|------|-------------|
| **Istio** | Full-featured service mesh |
| **Linkerd** | Lightweight service mesh |
| **Consul service mesh** | HashiCorp service mesh (formerly Consul Connect) |
| **Cilium** | eBPF-based networking |
| **AWS App Mesh** | Discontinued; do not select. See `references/integration-patterns.md` |

## Step 4: Integration Contracts

### API Specification

- **OpenAPI/Swagger** for REST
- **AsyncAPI** for event-driven
- **gRPC Proto** for gRPC

### Schema Management

| Strategy | Description |
|----------|-------------|
| **Schema Registry** | Central schema storage |
| **Schema Evolution** | Backward/forward compatibility |
| **Contract Testing** | Verify schema compliance |

For every integration, document ownership, idempotency, retry and timeout
semantics, ordering, replay or deduplication behavior, and the path for poison
messages or partial failure. Put translation at a boundary rather than leaking a
partner's schema into the domain model.

## Step 5: Integration Security

| Concern | Solution |
|---------|----------|
| **Identity and access** | Workload mTLS, scoped OAuth access tokens; OIDC for user identity |
| **Authorization** | Enforce resource/tenant policy in the owning service and at the gateway |
| **Encryption** | TLS in transit, encryption at rest |
| **Rate Limiting** | Per-client, per-endpoint |
| **Input Validation** | Schema validation at gateway |

## Step 6: Integration Monitoring

| Metric | Description |
|--------|-------------|
| **Latency** | Request/response time |
| **Throughput** | Messages per second |
| **Error Rate** | Failed integrations |
| **Availability** | Uptime of integration points |

## Examples

- Design an API gateway strategy with a BFF per client type.
- Evaluate whether a service mesh is justified for a 12-service platform.
- Bridge a legacy SOAP system into an event-driven platform with a translator.

## Common Gotchas

- Select a mesh from workload identity, traffic-policy and operational needs; no universal service-count threshold justifies it.
- Potential all-to-all connections grow quadratically, but actual topology may
  be sparse. Add mediation for evidenced ownership, translation or policy needs,
  not an arbitrary connection count.
- Schema changes without a registry and compatibility rules break consumers silently.
- A gateway or mesh cannot make an unsafe retry safe; preserve operation semantics at the contract boundary.

## Further Reading

- `references/integration-patterns.md` — More messaging patterns, anti-patterns and the lifecycle of products

### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| AWS App Mesh | Support ended on 2026-09-30 |
| OpenAPI | 3.2.1, September 2026 |
| AsyncAPI | 3.1.0, January 2026 |

## Cross-skill handoff

Consume system owners, data authority and trust boundaries before drawing connections.
Give arch-api synchronous contracts and arch-event asynchronous contracts, including
deadline, retry owner, idempotency, ordering and schema compatibility. Reconcile
gateway, client and mesh retries with arch-resilience; enforce resource authorization in
the owning service as well as at the edge.

## Related Skills

- **arch-api** - Contract design for the integrated surfaces
- **arch-event** - Async messaging patterns
- **arch-microservices** - Service-to-service communication
