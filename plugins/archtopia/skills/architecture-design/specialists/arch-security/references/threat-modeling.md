# Threat Modeling Reference

## STRIDE Threat Model

| Threat | Description | Mitigation |
|--------|-------------|------------|
| **Spoofing** | Identity impersonation | MFA, certificates, tokens |
| **Tampering** | Unauthorized data modification | Authenticated MACs or signatures with protected keys; unkeyed checksums detect accidental corruption only |
| **Repudiation** | Denying actions | Audit logging, non-repudiation |
| **Info Disclosure** | Data leakage | Encryption, access control |
| **Denial of Service** | Availability attack | Rate limiting, DDoS protection |
| **Elevation of Privilege** | Unauthorized access | Least privilege, RBAC |

## Optional historical DREAD rubric

Use only if the organization has adopted and calibrated it. Prefer scenario-specific likelihood, impact, evidence and residual-risk disposition; averaging ordinal scores does not establish objective risk.

| Factor | Question | 1-3 (Low) | 4-6 (Medium) | 7-10 (High) |
|--------|----------|-----------|--------------|-------------|
| Damage | Impact if exploited | Minimal | Data exposure | Complete compromise |
| Reproducibility | How easy to reproduce | Random | Some conditions | Always works |
| Exploitability | Skill needed | Advanced | Moderate | Script kiddie |
| Affected Users | Scope | Few | Some | All |
| Discoverability | How easy to find | Obscure | Some research | Public knowledge |

## OWASP ASVS 5.0 Verification Levels

The levels add up: level 2 includes level 1, and level 3 is the whole standard.
The shares are those that the standard gives.

| Level | Description | Use Case |
|-------|-------------|----------|
| **Level 1** | The starting point, about 20% of the requirements | A first goal, for example an early product with little sensitive data |
| **Level 2** | About 70%, together with level 1 | What most applications should strive for |
| **Level 3** | All requirements | Applications that must show the highest level, for example online banking |

The organization chooses the level from its own risk. Write the version with each
requirement ID, because the numbers changed between 4.0.3 and 5.0. OWASP does not
certify applications, so do not write "ASVS certified".

## Versioned security verification

Use [OWASP Top 10:2025](https://top10.owasp.org/2025/) as risk-awareness guidance,
not a complete compliance standard. Pin the chosen ASVS/control baseline and
record criterion IDs, threats, controls, evidence and residual-risk disposition.
Do not reuse category numbers from another edition.

| Standard / edition | Criterion | Threat / target IDs | Planned control | Verification evidence | Human disposition |
| --- | --- | --- | --- | --- | --- |

## Attack Trees

```
Goal: Steal User Data
├── Bypass Authentication
│   ├── Brute Force
│   ├── Credential Stuffing
│   └── Session Hijacking
├── Exploit Vulnerabilities
│   ├── SQL Injection
│   ├── XSS
│   └── SSRF
└── Social Engineering
    ├── Phishing
    └── Pretexting
```

## Security Design Principles

1. **Least Privilege** - Grant minimum required access
2. **Defense in Depth** - Multiple security layers
3. **Fail Secure** - Default to secure state
4. **Separation of Duties** - Divide critical operations
5. **Keep it Simple** - Simplicity reduces attack surface
6. **Zero Trust** - Never trust, always verify
