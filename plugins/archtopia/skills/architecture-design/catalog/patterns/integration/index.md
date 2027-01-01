# Integration and evolution

**How should clients reach capabilities?** Direct calls are simpler for one stable API.

Each pattern describes one variant of a small structure. A diagram cannot show that it works, so do the check too.

| ID | Use when | Cost or limitation | Verify beyond the diagram | Related controls | Reference |
| --- | --- | --- | --- | --- | --- |
| [PAT-004 Gateway routing](gateway-routing.pattern.json) | One endpoint selects a backend for each request. | Central routing adds latency and a shared failure point. | Verify route isolation and independent authorization at each backend. | SEC-003, ARC-004 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing) |
| [PAT-005 Gateway aggregation](gateway-aggregation.pattern.json) | One client response requires data from multiple APIs. | The slowest dependency can dominate latency. | Delay one dependency and verify the specified deadline and partial-result policy. | PERF-001, OPS-007 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation) |
| [PAT-006 Anti-corruption layer](anti-corruption-layer.pattern.json) | An external model conflicts with local business semantics. | Translation rules must evolve with both contracts. | Check unit conversions, unknown values and error mapping against agreed examples. | ARC-004, ARC-005 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) |
| [PAT-007 Strangler Fig](strangler-fig.pattern.json) | Replace a legacy capability incrementally behind a stable entry point. | Coexistence requires clear ownership and a retirement plan. | Switch one route back and reconcile writes before retiring the old implementation. | ARC-011, OPS-004 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig) |
| [PAT-008 Asynchronous request-reply](async-request-reply.pattern.json) | Work exceeds the interactive request deadline and clients can poll. | Status storage, expiration and polling add load. | Follow an accepted operation to success, failure and expiry; acceptance alone is not success. | ARC-016, SEC-010 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply) |
| [PAT-023 Backends for frontends](backends-for-frontends.pattern.json) | Client types need different response shapes, release cycles or limits. | Each backend is another deployment; shared logic can drift into copies. | Bypass each backend and verify that the shared service still enforces business rules and authorization. | SEC-003, PERF-010 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) |
