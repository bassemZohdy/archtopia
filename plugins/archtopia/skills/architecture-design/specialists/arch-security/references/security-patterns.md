# Security Patterns Reference

## Authentication Patterns

| Pattern | Use Case | Complexity |
|---------|----------|------------|
| **OAuth 2.0** | Delegated authorization; not an identity protocol | Medium |
| **OpenID Connect** | Identity layer on OAuth | Medium |
| **SAML** | Enterprise SSO | High |
| **JWT** | Token format, not an authentication protocol; validate issuer, audience, algorithm, expiry and revocation strategy | Context-dependent |
| **API Keys** | Service-to-service | Low |

## Authorization Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **RBAC** | Role-based access | Standard apps |
| **ABAC** | Attribute-based | Complex rules |
| **PBAC** | Policy-based | Fine-grained control |
| **ACL** | Access control lists | File systems |

## Data Protection

| Layer | Method | Standard |
|-------|--------|----------|
| **At Rest** | AES-256 | Database, files |
| **In Transit** | TLS 1.3 | Network |
| **In Use** | Confidential computing | Specialized |
| **Key Management** | HSM, KMS | AWS KMS, Azure Key Vault |
| **Post-quantum readiness** | Crypto inventory, hybrid key exchange, then PQC signatures | NIST FIPS 203/204/205 |

### Post-quantum migration

Prioritize by data lifetime ("harvest now, decrypt later") and by signing roots
with long validity. Keep algorithms configurable so a later change does not
require redesign.

NIST published new dates on 2026-12-30. They replace the dates of 2030 and 2035 in
NIST IR 8547, which many texts still quote.

| From | Curves below 384 bits, such as P-256 and Ed25519 | RSA from 2048 bits, P-384 and larger curves |
|------|------|------|
| Now | Deprecated; NIST recommends moving off them now | Acceptable |
| After 2027-12-31 | Disallowed, except to verify old signatures and to recompute keys of protected data | Acceptable |
| After 2028-12-31 | Disallowed, with the same exception | Deprecated |
| After 2032-12-31 | Disallowed, with the same exception | Planned to be generally disallowed |

Source: [NIST transition timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines),
read on 2026-12-31. NIST changes this page when research moves, so read it again before
you set a date for a project.

- "Deprecated" means still usable, with a risk that somebody has to accept. It does not mean broken.
- The dates bind those who must follow NIST standards. For others they are guidance. Ask which
  sector, customer or government rule applies.
- For a new system, do not choose P-256 or Ed25519 out of habit. Compare what the platform,
  the clients and the certificate authority support today, and write the choice down as a decision with an end date.
- The targets are ML-KEM (FIPS 203) for key establishment, and ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for signatures.
- AES is not affected by these dates.

## API Security

- Rate limiting per client/IP
- Input validation and sanitization
- Output encoding
- CORS configuration
- Content Security Policy

## Identity and delegation

Apply the [OAuth security BCP (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700.html)
to the chosen client/flow, and [RFC 10017](https://www.rfc-editor.org/rfc/rfc10017.html) to an
application that runs in the browser. OAuth 2.1 is still a draft: do not cite it as a standard. Use OIDC for user authentication, scoped access tokens
for authorization, and independent workload credentials where appropriate. Do
not forward a user token to an audience it was not issued for. Define revocation,
session lifetime, tenant isolation and delegated action limits.
