# Cloud Architecture Deep Dive

This file adds to `../instructions.md`. The pillars of AWS and Azure, the patterns for
compute, data and integration, and the ways to save cost stand there.

**Source:** AWS Well-Architected, Azure Well-Architected, Google Cloud Architecture Center

## Questions for a Well-Architected Review

| Pillar | Key Questions |
|--------|---------------|
| **Operational Excellence** | How do you run and monitor systems? |
| **Security** | How do you protect data and systems? |
| **Reliability** | How do you recover from failures? |
| **Performance Efficiency** | How do you use resources efficiently? |
| **Cost Optimization** | How do you avoid unnecessary costs? |
| **Sustainability** (AWS, Google Cloud) | How do you minimize environmental impact? |

Use the set of pillars of the provider. They are not the same everywhere.

## Cloud Migration Strategies

Use the [AWS seven-strategy taxonomy](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html)
as a planning aid; estimate effort for the actual workload.

| Strategy | Description | Effort |
|----------|-------------|--------|
| **Rehost** | Lift and shift | Low |
| **Relocate** | Move the platform without redesigning applications | Platform-dependent |
| **Replatform** | Minor optimizations | Medium |
| **Repurchase** | Move to SaaS | Medium |
| **Refactor** | Re-architecture | High |
| **Retire** | Turn off | Low |
| **Retain** | Keep as-is | None |

## Cloud Security

| Concern | Solution |
|---------|----------|
| **Identity** | Workload identity, SSO, MFA, least privilege |
| **Network** | Private networks, security groups |
| **Data** | Encryption at rest and in transit |
| **Evidence** | Audit log of the provider, record of configuration changes |
