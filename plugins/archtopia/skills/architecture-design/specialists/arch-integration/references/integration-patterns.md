# Integration Patterns Reference

This file adds to `../instructions.md`. The common patterns, the gateway, the service mesh,
the security table and the contracts stand there and are not repeated here.

**Source:** Enterprise Integration Patterns (Hohpe & Woolf), microservices.io

## More Messaging Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Message Endpoint** | Application connection to a channel | Integration |
| **Message Channel** | Named connection between sender and receiver | Simple messaging |
| **Datatype Channel** | One type of message per channel | Strong typing |
| **Invalid Message Channel** | For messages that a receiver cannot interpret; a dead letter channel is for messages that cannot be delivered | Error handling |
| **Content Enricher** | Add missing information | Data enrichment |
| **Content Filter** | Remove unwanted information | Data filtering |
| **Splitter** | Break message into parts | Parallel processing |
| **Claim Check** | Store the large payload, send a reference to it | Payload management |

## Integration Anti-Patterns

| Anti-Pattern | Problem | Solution |
|--------------|---------|----------|
| **Unmanaged integration coupling** | Changes ripple through undocumented contracts | Establish ownership/contracts; add mediation only when it reduces measured coupling |
| **Integration Monolith** | Single integration point | Decompose |
| **Shared Database** | Tight coupling | Separate data |
| **Synchronous Everything** | Cascading failures | Use async where the caller does not need the result at once |
| **No Schema Evolution** | Breaking changes | Version schemas, keep them backward compatible |

## Product lifecycle

Before adopting a listed tool, verify its support lifecycle and target runtime.
[AWS App Mesh was discontinued on September 30, 2026](https://docs.aws.amazon.com/app-mesh/latest/userguide/what-is-app-mesh.html):
its console and resources are no longer accessible. Do not select it; treat any
remaining configuration as migration evidence and confirm the replacement mesh or
service-to-service networking option against the target runtime.
