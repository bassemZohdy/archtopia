# Security: availability and recovery

The first and the second check say which evidence to ask for. Without evidence the result is unknown. The word in code style is the name of the check in the JSON file. "Own rule" means that this catalog names no outside source: do not present it as an outside standard.

| ID | Priority | Control | Requirement | First check | Second check | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [SEC-039](sec-039.requirement.json) | P2 | Capacity and availability assurance | Base production sizing and high-availability design on measured workload and failure behavior. | `capacity`: Compare representative load results with defined service targets and sizing for compute, network and state dependencies. | `continuity`: Verify failover against recovery targets and confirm readiness of transport security, dependent services and applicable licensing constraints. | own rule |
| [SEC-040](sec-040.requirement.json) | P2 | Backup and restoration | Maintain protected recovery copies and demonstrate restoration within approved recovery targets. | `independence`: Verify that routine production credentials cannot alter or delete all recovery copies and that backup integrity is checked. | `restore`: Restore representative data and configuration in isolation; compare elapsed time and data loss with approved targets and verify access controls before return to service. | [NIST CP-9, CP-10](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) |
