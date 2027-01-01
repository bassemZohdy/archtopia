---
name: arch-security
description: Design and review secure architectures with threat modeling, zero-trust controls, identity, supply-chain security, OWASP verification and compliance. Use when assessing security posture, hardening APIs and systems, protecting secrets, or reviewing SOC 2, GDPR, HIPAA or PCI DSS requirements.
---

# Security Architecture

Systematic approach to designing and reviewing secure architectures.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Keep standalone tasks
within their requested scope. Use `assets/review-template.md` and record threat/control IDs and selected standard edition, trust boundaries, residual risk, verification evidence and human security disposition.
Return evidence-linked proposals and VER plans, not invented approvals or delivery proof.

## Controls from the catalog

The catalog holds security controls with an ID, a requirement, checks and a source.
Use them for a design and for a review, so that the advice can be checked.

1. Read `../../catalog/by-skill.md`, the row `arch-security`. It names the groups and says how many to load.
2. Pick the groups from the assets and the trust boundaries of this task, not from habit.
3. Open the index of each group. Name the ID, the requirement and what the evidence shows.
4. In a design, tie each control to a threat and to a part of the system. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
5. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
6. When no control fits, write the finding without an ID. Never make up an ID.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

```
1. Identify Assets → What are we protecting?
2. Threat Model → What can go wrong? (STRIDE)
3. Assess Risk → How likely, impactful and evidenced?
4. Design Controls → How to mitigate?
5. Review Implementation → Are controls effective?
6. Document → Security architecture record
```

## Step 1: Identify Assets

Categorize what needs protection:

| Asset Type | Examples | Sensitivity |
|------------|----------|-------------|
| **Data** | PII, credentials, secrets, health records | Critical |
| **Services** | APIs, payment processing, auth systems | High |
| **Infrastructure** | Servers, databases, networks | High |
| **Code** | Source code, algorithms, IP | Medium |
| **Users** | Accounts, sessions, tokens | High |

## Step 2: Threat Model (STRIDE)

| Threat | Description | Example |
|--------|-------------|---------|
| **S**poofing | Impersonating someone | Fake login, phishing |
| **T**ampering | Modifying data | SQL injection, XSS |
| **R**epudiation | Denying actions | Log forgery, no audit trail |
| **I**nformation Disclosure | Leaking data | Data breach, verbose errors |
| **D**enial of Service | Availability attack | DDoS, resource exhaustion |
| **E**levation of Privilege | Gaining unauthorized access | Privilege escalation, JWT forgery |

**Process:**
1. List all entry points (APIs, UI, files)
2. Trace assets through processes, stores, data flows and trust boundaries;
   apply relevant STRIDE threats beyond the entry points
3. Document threats with severity

## Step 3: Risk Register

Use a documented, scenario-specific likelihood × impact rubric. Include
preconditions, affected assets, attack paths, existing controls, residual risk,
confidence and owner. Do not present a numeric score as objective truth or as a
substitute for a security decision.

| Likelihood | Impact | Disposition |
|------------|--------|-------------|
| High | High | Block or require explicit risk acceptance |
| High | Low / Medium | Mitigate, monitor and time-box residual risk |
| Low / Medium | High | Add defense-in-depth and verify recovery |
| Low | Low | Record rationale and monitor for change |

## Step 4: Security Patterns

### Authentication
- OpenID Connect for federated user authentication; OAuth 2.0 for delegated API authorization
- Multi-factor authentication (MFA)
- Passwordless (WebAuthn, FIDO2)
- Choose opaque sessions or JWT access tokens from revocation, client and threat requirements; protect refresh credentials and validate token purpose

### Authorization
- Role-Based Access Control (RBAC)
- Attribute-Based Access Control (ABAC)
- Policy-Based Access Control (PBAC)
- Principle of least privilege
- Deny by default and recheck resource/tenant permission on every access path,
  including background jobs, exports and support/admin operations.

### Data Protection
- Encryption at rest (AES-256)
- Encryption in transit (TLS 1.3), also between internal services and through proxies and queues
- Key management (HSM, KMS)
- Data masking and tokenization
- Cryptographic agility: inventory algorithms, keys and certificates; plan the
  post-quantum migration (NIST FIPS 203/204/205: ML-KEM, ML-DSA, SLH-DSA), starting
  with long-lived confidential data and hybrid key exchange where the stack supports it.
  The dates moved forward in December 2026: read the post-quantum section of
  `references/security-patterns.md` before you choose a key type for a new system

### API Security
- Rate limiting and throttling
- API key management
- OAuth 2.0 flows, as the current best practice documents describe them (`references/security-patterns.md`)
- Input validation and sanitization

### Supply Chain and Platform Security
- Pin and verify dependencies, base images, actions and model artifacts.
- Produce and verify SBOMs and build provenance for release artifacts.
- Keep secrets out of source, logs, prompts and telemetry; rotate and revoke them.
- Apply least privilege at workload, service-account and deployment boundaries.

## Step 5: OWASP Top 10:2025 Checklist

- [ ] A01:2025 Broken Access Control
- [ ] A02:2025 Security Misconfiguration
- [ ] A03:2025 Software Supply Chain Failures
- [ ] A04:2025 Cryptographic Failures
- [ ] A05:2025 Injection
- [ ] A06:2025 Insecure Design
- [ ] A07:2025 Authentication Failures
- [ ] A08:2025 Software or Data Integrity Failures
- [ ] A09:2025 Security Logging and Alerting Failures
- [ ] A10:2025 Mishandling of Exceptional Conditions

## Step 6: Compliance Requirements

| Standard | Scope | Key Requirements |
|----------|-------|------------------|
| **SOC 2** | Service organizations | Trust service criteria, audits |
| **GDPR** | Establishment/targeting/monitoring scope under Article 3 | Lawful processing, protection and rights |
| **HIPAA** | Covered entities/business associates and applicable PHI | Safeguards and applicable agreements |
| **PCI DSS** | Payment card data | Cardholder data protection |
| **ISO 27001** | Information security | ISMS implementation |

For control mapping, audit trails, and evidence collection, see **arch-compliance**.

For web-application verification, map controls to a pinned OWASP ASVS version;
for AI systems, add the current OWASP GenAI risk set to the threat model rather
than treating the general web Top 10 as sufficient. Name the edition with each
number: the lists for LLM applications of 2025 and 2026 use the same numbers for
different risks.

## Examples

- Threat model a new public API using STRIDE and the OWASP Top 10.
- Review authorization for a multi-tenant SaaS app.
- Assess compliance requirements for a payment system handling card data.

## Common Gotchas

- Do not write generic "best practice" advice without naming the threat and the control.
- Separate authentication from authorization when analyzing failures.
- Treat logging and monitoring as security controls, not just operational concerns.
- Do not use DREAD or another universal score without documenting its scale, evidence and decision authority.

## Further Reading

- `references/security-deep-dive.md` — Security Architecture Deep Dive
- `references/security-patterns.md` — Security Patterns Reference
- `references/threat-modeling.md` — Threat Modeling Reference
- [OWASP ASVS](https://github.com/OWASP/ASVS) — Versioned application verification requirements
- [OWASP Top 10:2025](https://top10.owasp.org/2025/) — Web application risk categories
- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) and [for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026) — Risks of AI systems

### Editions and dates

These were looked up on 2026-12-31. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| OWASP Top 10 | 2025 |
| OWASP ASVS | 5.0.0, May 2025 |
| OWASP Top 10 for LLM Applications | 2026 |
| OWASP Top 10 for Agentic Applications | 2026 |
| NIST Cybersecurity Framework | 2.0 |
| NIST transition dates for cryptography | Page of 2026-12-30 |
| OAuth 2.0 best practice | RFC 9700, and RFC 10017 of August 2026 for browser apps |
| OAuth 2.1 | Still a draft |
| PCI DSS | 4.0.1 |

## Cross-skill handoff

Consume data flows, actors and trust boundaries from arch-data, arch-api and arch-integration. Distinguish user identity, workload identity and delegated authority;
validate issuer, audience, token purpose and tenant/resource authorization at each
boundary. Give arch-test negative authorization and revocation cases and arch-observability redacted security signals. OAuth authorization alone is not user
authentication; use an identity protocol such as OpenID Connect when needed.

## Related Skills

- **arch-compliance** - Regulatory requirements and audit trails
- **arch-api** - API-specific security controls
- **arch-ai** - Prompt injection and AI-specific threats
- **arch-devops** - Secrets management and pipeline security
