# Security Architecture Deep Dive

**Source:** OWASP ASVS 5.0, NIST Cybersecurity Framework 2.0

## Security Architecture Principles

| Principle | Description | Implementation |
|-----------|-------------|----------------|
| **Defense in Depth** | Multiple security layers | WAF + Auth + Encryption |
| **Least Privilege** | Minimum required access | RBAC, just-in-time access |
| **Zero Trust** | Never trust, always verify | mTLS, continuous auth |
| **Fail Secure** | Default to secure state | Deny by default |
| **Separation of Duties** | Divide critical operations | Multi-person approval |
| **Economy of Mechanism** | Keep design simple | Minimal attack surface |
| **Complete Mediation** | Check every access | Authorization on every request |
| **Open Design** | Don't rely on obscurity | Security through transparency |
| **Psychological Acceptability** | Security shouldn't hinder usability | SSO, passwordless |
| **Weakest Link** | Strengthen the weakest point | Holistic security |

## OWASP ASVS 5.0 Verification Levels

See the table in the [threat-modeling reference](threat-modeling.md).

## Threat Modeling Frameworks

### STRIDE and risk assessment

Use the same reference to enumerate threats.
For each concrete scenario, record prerequisites, affected assets, likelihood,
impact, control evidence and residual risk. A STRIDE category does not imply a
fixed risk score or correspond to one DREAD factor. Use DREAD only when adopted
and calibrated by the organization.

### Attack Trees

```
Goal: Compromise System
├── Physical Access
│   ├── Theft
│   └── Social Engineering
├── Network Access
│   ├── Man-in-the-Middle
│   └── DNS Spoofing
├── Application Attack
│   ├── Injection (SQL, XSS)
│   ├── Broken Authentication
│   └── Insecure Deserialization
└── Social Engineering
    ├── Phishing
    └── Pretexting
```

## Security Testing Checklist

### Static Analysis
- [ ] SAST tools configured (SonarQube, Checkmarx)
- [ ] Dependency scanning (Snyk, OWASP Dependency-Check)
- [ ] Secret detection (GitLeaks, TruffleHog)
- [ ] Container scanning (Trivy, Clair)

### Dynamic Analysis
- [ ] DAST tools configured (OWASP ZAP, Burp Suite)
- [ ] Penetration testing scheduled
- [ ] Vulnerability scanning automated
- [ ] Security headers validated

### Compliance Checks
- [ ] OWASP Top 10 addressed
- [ ] Chosen ASVS version and level verified
- [ ] Privacy regulations compliant
- [ ] Security logging complete
