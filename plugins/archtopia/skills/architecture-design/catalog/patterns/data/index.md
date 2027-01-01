# Data and consistency

**What is the authoritative state?** Start with one transactional store unless read scale, history or partitioning warrants more.

Each pattern describes one variant of a small structure. A diagram cannot show that it works, so do the check too.

| ID | Use when | Cost or limitation | Verify beyond the diagram | Related controls | Reference |
| --- | --- | --- | --- | --- | --- |
| [PAT-014 Cache-aside](cache-aside.pattern.json) | Repeated reads justify caching and bounded staleness is acceptable. | Cold starts and invalidation races can increase load or return stale data. | Change a record during a cache miss and measure stale visibility and origin load. | ARC-015, PERF-002 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) |
| [PAT-015 CQRS](cqrs.pattern.json) | Commands and queries need different models. This variant projects to a separate read store. | Projection delay complicates read-after-write behavior. Separate stores are not required by CQRS. | Rebuild the projection and compare results and lag with the authoritative store. | ARC-005, PERF-003 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs) |
| [PAT-016 Event sourcing](event-sourcing.pattern.json) | Reconstructing state from business history is essential. | Event evolution, replay and deletion obligations complicate operations. | Replay old and new event versions without repeating external effects; compare reconstructed state. | ARC-005, SEC-013 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) |
| [PAT-017 Sharding](sharding.pattern.json) | A single store cannot meet measured capacity requirements and a partition key exists. | Hot partitions and cross-shard operations complicate growth. | Measure skew and verify routing and record integrity during rebalancing. | PERF-006, ARC-005 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding) |
