# Application structure

**How should I structure an application?** Keep a simple in-process design if no independent boundary is justified.

Each pattern describes one variant of a small structure. A diagram cannot show that it works, so do the check too.

| ID | Use when | Cost or limitation | Verify beyond the diagram | Related controls | Reference |
| --- | --- | --- | --- | --- | --- |
| [PAT-001 Three-tier](three-tier.pattern.json) | Web presentation, business operations and persistence have distinct responsibilities. | Each tier adds a boundary; simple applications may not need separate hosts. | Check that the client cannot access the database directly. | ARC-003, SEC-043 | [FINOS](https://calm.finos.org/core-concepts/patterns/) |
| [PAT-002 Ports and adapters](ports-and-adapters.pattern.json) | Domain behavior must run independently of delivery or storage technology. | Port definitions and adapters add maintenance. Logical roles need not be separate deployments. | Replace the storage adapter in a test; verify that the core owns the port and imports no concrete adapter. | ARC-003, ARC-009 | [AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/hexagonal-architecture.html) |
| [PAT-003 Pipes and filters](pipes-and-filters.pattern.json) | Processing stages can be independently replaced or reused. | Intermediate formats and partial failures complicate retries. | Reprocess an interrupted batch and reconcile rejected and completed items. | ARC-004, ARC-006 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters) |
