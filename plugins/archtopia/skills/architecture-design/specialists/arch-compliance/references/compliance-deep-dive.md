# Compliance Deep Dive

This file adds to `../instructions.md`. The lists of regulations, audit events, log
retention and data classes stand there and are not repeated here.

**Source:** GDPR text, HIPAA rules, PCI DSS 4.0.1, SOC 2 Trust Services Criteria

## GDPR

### Principles in practice (Article 5)

| Principle | Typical implementation |
|-----------|------------------------|
| **Lawfulness** | Consent, contract or legitimate interest, recorded per purpose |
| **Purpose limitation** | Privacy policy, data mapping |
| **Data minimization** | Field validation, retention policies |
| **Accuracy** | User self-service, validation |
| **Storage limitation** | Retention schedules, automated deletion |
| **Integrity and confidentiality** | Encryption, access control |
| **Accountability** | Documentation, audits |

### Requests of people

Under [GDPR Article 12(3)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng),
respond without undue delay, normally within one month. This holds for access,
rectification, erasure, restriction, portability and objection. Complexity or request
volume may justify two additional months; inform the person within the first
month with reasons. Rights have conditions and exceptions; erasure is not absolute.

### Privacy by design (Article 25)

1. Implement appropriate technical measures
2. Integrate data protection into processing
3. Apply data protection principles
4. Implement necessary safeguards

### Breach notification (Articles 33–34)

Determine recipient, risk threshold and deadline, and put them into the incident
response plan. Under [GDPR Articles 33–34](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng),
controllers notify the authority without undue delay and, where feasible, within
72 hours of awareness, unless risk to individuals is unlikely; explain delays.
Processors notify controllers without undue delay. High-risk breaches normally
require notifying affected people without undue delay, subject to Article 34 exceptions.

A proposal of the European Commission would change these rules. On the date in
`../instructions.md` no adoption was found. Use the text in force.

## HIPAA

### Protected Health Information (PHI)

The examples in `../instructions.md` and device identifiers are possible identifiers,
not a rule that every name or device ID is PHI.
Apply the [HHS definition](https://www.hhs.gov/hipaa/for-professionals/privacy/laws-regulations/index.html):
individually identifiable health information held or transmitted by a covered
entity or business associate, subject to the rule's exclusions.

### Safeguards

The technical and administrative safeguards stand in `../instructions.md`. Access
control also covers automatic logoff. The physical safeguards are:

- Facility access controls
- Workstation use and security
- Device and media controls

### Retention evidence

[45 CFR 164.316](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.316)
specifies retention for required Security Rule documentation. Identify the actual
record class and applicable policy before applying that period to logs or medical
records. Retention and erasure decisions need a documented applicability owner.

## PCI DSS 4.0.1

Use the adopted requirements in the [PCI SSC document library](https://www.pcisecuritystandards.org/document_library/).
The summary below groups requirements; it is not a complete control checklist.

| Requirement | Description |
|-------------|-------------|
| **Build secure networks** | Network security controls, secure configurations |
| **Protect account data** | Minimize storage, strong cryptography in storage and transit |
| **Maintain vulnerability management** | Anti-malware, secure software development, patching |
| **Implement strong access** | Unique IDs, physical access control |
| **Monitor networks** | Track, monitor, audit |
| **Maintain policy** | Information security policy |

The cardholder data environment covers card numbers (PAN), cardholder names,
expiration dates and service codes.

## SOC 2 Trust Services Criteria

| Criteria | Typical controls |
|----------|------------------|
| **Security** | Access controls, monitoring |
| **Availability** | Redundancy, disaster recovery |
| **Processing integrity** | Validation, reconciliation |
| **Confidentiality** | Encryption, access control |
| **Privacy** | Consent, data minimization |
