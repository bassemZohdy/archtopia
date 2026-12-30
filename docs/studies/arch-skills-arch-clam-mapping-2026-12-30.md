# arch-skills and arch-clam: mapping study (30 December 2026)

Read-only study. Nothing was changed in either repository: no commits, branches or pull requests.

**Sources read**

- `bassemZohdy/arch-clam` at `26e9e0e` (main, after PRs 1 and 2): package `calm-common` 0.2.0, FINOS CALM 1.4, `@finos/calm-cli` 1.78.0. No git tag exists yet.
- `bassemZohdy/arch-skills` at `2a62d93` (main, plugin 0.5.3): `review-catalog/catalogs/core.catalog.json` (schema 1.1.0, catalog 0.2.0, status `proposed`), `review-catalog/checks/core.checks.json`, and the skills `arch-patterns`, `arch-review`, `arch-ai`, `arch-event`, `arch-integration`, `arch-resilience`, `arch-perf` and others.
- The ArchTeller CALM analysis of today (`/mnt/project-files/archteller/calm-analysis-2026-12-30.md`) for what ArchTeller reads.

**Counts as they stand today** (the coordinator's brief said 100 controls and 20 patterns; main now has more):

| | arch-clam | arch-skills |
| --- | --- | --- |
| Controls / rules | 104 controls (44 P1, 55 P2, 5 P3) | 42 rules under 14 criteria, 37 sources |
| Automated checks | none | 12 checks covering the 9 `automatable` rules |
| Patterns | 26 CALM pattern templates | about 20 named patterns spread across 10 skills, plus 3 anti-patterns and 5 decision areas in the catalog |
| Standards / decorators | 22 standards (12 component, 10 decorator payload) | none |
| CALM mentioned | everywhere | nowhere (no match for "CALM" or "FINOS" in the whole repo) |

---

## 1. Mapping

Legend: **Same** = both state the same outcome; **Partial** = overlapping but one side is narrower, weaker or at another stage; **Missing in arch-clam** = no control covers it; **Missing in arch-skills** = no catalog rule covers it; **Conflict** = the two say things that cannot both hold as written (section 1.4).

### 1.1 arch-skills rules against arch-clam controls

Result: **7 Same, 13 Partial, 22 Missing in arch-clam.** Of the 22 missing, 16 are about *how an architecture description is written or how a review is run* (they belong in arch-skills); 6 are outcome rules that arch-clam could adopt as controls.

| Rule | What it says (short) | arch-clam | Relation | Note |
| --- | --- | --- | --- | --- |
| RULE-001 | Quality attributes as six-part scenarios | ARC-001 Quality scenarios | Same | ARC-001 adds a link to a decision and a repeatable measurement; RULE-001 names all six scenario parts. |
| RULE-002 | Record the product-quality model edition (ISO 25010) | none | Missing in arch-clam | Method (edition pinning). Keep in arch-skills. |
| RULE-003 | Each stakeholder concern addressed by a view (42010) | none | Missing in arch-clam | Method (description completeness). |
| RULE-004 | State the architecture-description standard edition | none | Missing in arch-clam | Method. |
| RULE-005 | Record the security verification baseline (ASVS edition) | none (SEC-038 is related) | Missing in arch-clam | Method. SEC-038 tests releases, it does not name a baseline. |
| RULE-006 | Each threat linked to a control, verification and residual-risk disposition | SEC-048 Threat modeling | Same | SEC-048 `treatment` evidence says the same. |
| RULE-007 | OAuth BCP; no user token forwarded to another audience | SEC-002 Service identity, SEC-003 Delegated authorization | Partial | arch-clam covers the outcome (intended recipient, no privilege expansion) but not OAuth BCP by name. |
| RULE-008 | OpenAPI edition stated | none (ARC-004 related) | Missing in arch-clam | Method/notation. |
| RULE-009 | AsyncAPI edition stated | none (ARC-004 related) | Missing in arch-clam | Method/notation. |
| RULE-010 | HTTP errors use RFC 9457 problem details | none (ARC-004 checks error-response compatibility) | Missing in arch-clam | Candidate for arch-clam: a contract standard or an ARC-004 evidence field. |
| RULE-011 | Retryable operations *state* whether repeating them is safe | ARC-012 Request idempotency | Partial (degree) | ARC-012 requires *preventing* extra effects and testing duplicates. arch-clam is stricter. |
| RULE-012 | Decisions recorded with context, options, consequences | ARC-002 Decision records | Same | ARC-002 adds an accountable reviewer and supersession review. |
| RULE-013 | Each committed characteristic has a fitness function with run output | ARC-009 Architecture conformance, PERF-008 Performance regression | Partial | arch-clam covers structural drift and performance regression only, not fitness functions in general. |
| RULE-014 | Telemetry follows a pinned OpenTelemetry semantic-conventions version | none (OPS-010 related) | Missing in arch-clam | Method/notation. OPS-010 is trace propagation, a different concern. |
| RULE-015 | Delivery measured with the five DORA metrics | none | Missing in arch-clam | Candidate for arch-clam (operational outcome), or keep as method. |
| RULE-016 | Provenance claims name the SLSA version and verified track | SEC-036 Component provenance | Partial | SEC-036 requires verified provenance; RULE-016 requires naming what was verified. Complementary. |
| RULE-017 | Each operation on shared data states its consistency guarantee | ARC-005 Data authority, ARC-015 Cache consistency | Partial | ARC-005 works per record type, RULE-017 per operation. |
| RULE-018 | Views agree with each other and with linked records | none (ARC-009 related) | Missing in arch-clam | Different: RULE-018 is record versus record, ARC-009 is record versus deployed system. |
| RULE-019 | Cross-concern contradictions reconciled across reviews | none | Missing in arch-clam | Method (review process). |
| RULE-020 | Each C4 diagram states its level | none | Missing in arch-clam | Notation. CALM has no C4 level. |
| RULE-021 | Timeouts and retries derived from the latency budget; nested policies fit | SEC-028 Bounded execution, OPS-007 | Partial | arch-clam bounds them but does not ask for derivation from a budget. |
| RULE-022 | One retry owner per boundary; total attempts capped | SEC-028 Bounded execution | Partial | The cap matches; "single retry owner" is missing in arch-clam. |
| RULE-023 | Each fallback states correctness, freshness and user-visible limits | OPS-007, OPS-012 | Partial | arch-clam says "bounded degraded behavior" without naming those three limits. |
| RULE-024 | RTO and RPO verified by restore and failover, including identity, keys, DNS | OPS-009 Disaster recovery, SEC-040 Backup and restoration | Same | arch-skills is more specific about what the exercise must include. |
| RULE-025 | Chaos experiments: hypothesis, blast radius, abort authority, owner | none | Missing in arch-clam | Candidate for arch-clam (new OPS control). |
| RULE-026 | Performance requirements are measurable targets under a stated workload, from an SLO | PERF-001 Response time, PERF-002 Sustained throughput | Same | |
| RULE-027 | Performance budgets tied to a journey, device and network class, SLO | PERF-001 | Partial | Device and network class are missing in arch-clam. |
| RULE-028 | Capacity plans rest on a workload model validated with production-like load | SEC-039 Capacity and availability assurance (also PERF-002, PERF-004) | Same | Note that arch-clam files this under security (see conflict C5). |
| RULE-029 | Each cache states its invalidation strategy | ARC-015 Cache consistency | Same | ARC-015 is stronger: it asks for measured stale visibility. |
| RULE-030 | Web responsiveness assessed with INP in the field | none | Missing in arch-clam | Candidate for arch-clam (frontend performance), or keep. |
| RULE-031 | Support lifecycle and target runtime verified *before* selection | OPS-006 Maintenance lifecycle | Partial (stage) | OPS-006 checks deployed versions; RULE-031 checks before choosing. |
| RULE-032 | Mandatory license, residency, security checks before scoring options | none (SEC-013, CMP-004 related) | Missing in arch-clam | Method (technology selection). |
| RULE-033 | Greenfield comparison does not reward the incumbent | none | Missing in arch-clam | Method. |
| RULE-034 | Vendor-specific dependence is a recorded decision with exit cost | ARC-010 Dependency exit planning | Partial | ARC-010 is stronger (exercise export and import) but P3; its own guide says raise it to P1 before a hard-to-reverse agreement. |
| RULE-035 | Cost alternatives compared on the same basis, incl. migration and exit | ARC-008 Cost accountability | Partial | ARC-008 tracks cost against a budget; it does not compare alternatives. |
| RULE-036 | FinOps Framework revision pinned | none | Missing in arch-clam | Method (edition pinning). |
| RULE-037 | Multi-provider billing normalized to a FOCUS version | none | Missing in arch-clam | Method (cost comparison). |
| RULE-038 | Each optimization records its business-value metric and before/after | ARC-008 (variance) | Partial | |
| RULE-039 | Commit to purchases only after right-sizing | none | Missing in arch-clam | Candidate for arch-clam (cost outcome, e.g. in ARC-008). |
| RULE-040 | Risk findings state impact, likelihood, action, owner, verification | none as a control; DEC-009 risk-review decorator is related | Missing in arch-clam | Method (finding format). |
| RULE-041 | Security risk ratings follow a documented rubric | none (DEC-009 related) | Missing in arch-clam | Method. |
| RULE-042 | Assumptions and evidence gaps recorded with locator and consequence | none (CMP-008 related) | Missing in arch-clam | Method. |

**The 12 checks in `core.checks.json`** cover RULE-002, 004, 005, 008, 009, 010, 013, 014 and 036. Eight of those nine rules are edition or notation rules with no arch-clam counterpart; only RULE-013 touches arch-clam (partially, through ARC-009 and PERF-008). So the automated checks are almost entirely arch-skills' own method content, and arch-clam's 104 controls have no automated checks at all. `calm validate` itself is the obvious first automated check that arch-clam could feed (for ARC-009 and RULE-018).

### 1.2 arch-clam controls against arch-skills rules

**22 of 104 controls** have a Same or Partial rule: ARC-001, 002, 005, 008, 009, 010, 012, 015; OPS-006, 007, 009, 012; PERF-001, 002, 008; SEC-002, 003, 028, 036, 039, 040, 048.

**82 controls are missing in the arch-skills catalog.** That does not mean the skills ignore them: a keyword probe of the skills' prose (rough, not a reading) finds related guidance for most of them, for example prompt injection (SEC-019) and tool least privilege (SEC-026) in `arch-ai`, outbox (ARC-014) in `arch-event` and `arch-data`, and data-subject requests (CMP-005) in `arch-compliance`. The gap is that this guidance never became evidence-testable rules. By group:

| Group | Controls with no catalog rule | Prose in skills? |
| --- | --- | --- |
| Architecture | ARC-003, 004, 006, 007, 011, 013, 014, 016, 017, 018 | Yes for all (event, data, integration, microservices skills) |
| Compliance | all 12 (CMP-001 to 012) | Mostly `arch-compliance`; no match found for CMP-009 privacy impact review or CMP-010 privacy notice |
| Operational | OPS-001, 002, 003, 004, 005, 008, 010, 011, 013, 014 | Yes, except OPS-003 production readiness (no match) |
| Performance | PERF-003, 004, 005, 006, 007, 009, 010, 011, 012 | Mostly; no match for PERF-011 blocking resource contention |
| Security | 41 of 48: everything except SEC-002, 003, 028, 036, 039, 040, 048 | Mostly `arch-security` and `arch-ai`; no match for SEC-041 account lifecycle; SEC-020 content safety and SEC-034 security monitoring have only passing mentions |

The AI and agent controls are the largest block: capability governance, model safety, knowledge and memory, and execution safety (SEC-006 to SEC-010 and SEC-018 to SEC-031), 19 controls. The arch-skills catalog has a rule for only one of them (SEC-028, partially), although `arch-ai` covers most of them in prose.

### 1.3 Patterns

**arch-clam's 26 patterns against arch-skills:**

| arch-clam pattern | arch-skills | Relation |
| --- | --- | --- |
| PAT-001 Three-tier | Layered (arch-patterns) | Partial: Layered is about code layers, Three-tier about deployment tiers |
| PAT-002 Ports and adapters | Hexagonal (arch-patterns, catalog REF-017) | Same |
| PAT-003 Pipes and filters | arch-patterns | Same |
| PAT-004 Gateway routing, PAT-005 Gateway aggregation | "API Gateway" (arch-patterns, arch-api, arch-integration) | Partial: one pattern in arch-skills, two in arch-clam |
| PAT-006 Anti-corruption layer | arch-ddd, arch-integration, arch-migration | Same |
| PAT-007 Strangler Fig | arch-migration, catalog REF-020 | Same |
| PAT-008 Asynchronous request-reply | arch-event, arch-integration | Same |
| PAT-009 Queue-based load leveling | only "Message Queue" in arch-perf | Missing in arch-skills |
| PAT-010 Competing consumers | arch-event | Same |
| PAT-011 Publish-subscribe | arch-event, arch-integration ("Event-Driven" in arch-patterns) | Same |
| PAT-012 Transactional outbox | arch-event, arch-data, arch-resilience | Same |
| PAT-013 Orchestrated saga | "Saga" in arch-patterns; arch-event covers choreography too | Partial: arch-clam has the orchestrated variant only |
| PAT-014 Cache-aside | arch-perf (references only) | Same |
| PAT-015 CQRS | arch-patterns, arch-event | Same. Both say separate stores are not required. |
| PAT-016 Event sourcing | arch-event | Same |
| PAT-017 Sharding | arch-data, arch-perf | Same |
| PAT-018 Circuit breaker, PAT-019 Bulkhead | arch-resilience, arch-microservices | Same |
| PAT-020 Health endpoint monitoring | arch-devops, arch-microservices (readiness and liveness) | Same |
| PAT-021 Idempotent consumer | arch-event, arch-data | Same |
| PAT-022 Claim check | arch-integration (references only) | Same |
| PAT-023 Backends for frontends | arch-api, arch-frontend | Same |
| PAT-024 Retrieval-augmented generation | arch-ai | Same |
| PAT-025 Model gateway | none (no gateway or routing wording in arch-ai) | Missing in arch-skills |
| PAT-026 Mediated tool execution | arch-ai tool rules (least privilege, confirmation, validate results outside the model) | Partial: the rules are there, not as a named pattern |

**In arch-skills but missing in arch-clam:** Clean architecture, Onion, Vertical slice, Modular monolith (catalog REF-019), strict versus relaxed layering, State machine, Service mesh, an event-streaming log, choreographed saga; the three anti-patterns with `remedied_by` links (Big ball of mud, Distributed monolith, Vendor lock-in); and the five decision areas (topology, interaction model, data ownership, deployment model, availability topology). Most of these are about code structure or style choice, which CALM topology templates express poorly. They should stay in arch-skills.

**Pattern guidance lives in Markdown.** The useful parts of an arch-clam pattern for `arch-patterns` (use when, cost, what to verify, related controls, reference) are in the table in `patterns/README.md`, not in the pattern JSON, which carries only a title, a one-line description and the topology. arch-skills could read the JSON reliably but would have to parse a Markdown table for the guidance.

### 1.4 Conflicts

| # | Conflict | arch-clam says | arch-skills says |
| --- | --- | --- | --- |
| C1 | Who sets strictness | `priorities.json` gives every control P1, P2 or P3, and "P2 still means before production: do not go live with an applicable P2 control unverified." | "The catalog never says how strictly a rule applies." A profile decides mandatory or advisory. |
| C2 | Evidence before it exists | A control attached in CALM must carry `owner`, `implementation` and a nonblank reference for every evidence field, or `calm validate` rejects it. | Missing evidence is `unknown`, never a pass, and nothing may be invented. A design-time CALM file would need placeholder strings, which read like real evidence. |
| C3 | Review-record vocabulary | DEC-003 control-review: `pending`, `met`, `not-met`, `not-applicable`, set by whoever writes the decorator. DEC-004 exception-request with an expiry. | Assessment: `pass`, `fail`, `unknown`; `not_applicable` is decided in the request with an authority, never by the assessor. Its own exceptions schema. Two record formats for the same thing. |
| C4 | Strength and stage | ARC-012 prevents duplicate effects and tests them; OPS-006 checks deployed versions. | RULE-011 only asks to state the behavior; RULE-031 checks lifecycle before selection. Not contradictions, but the same topic at different strengths, so a profile that pins both gets two different results for one question. |
| C5 | Category boundaries | SEC-039 (capacity) and SEC-040 (backup) sit under security. | The same concerns are `performance_scalability` and `resilience`. A folder-to-dimension mapping would misfile them; the crosswalk has to be per control. |
| C6 | Identifiers | `ARC-014`, `SEC-028`, `PAT-012`. | The schema only allows `REF-`, `CRIT-`, `RULE-`, `AREA-`, `OPT-` with digits, so an arch-clam ID cannot be used as a rule ID. |

---

## 2. What arch-skills would need

### 2.1 To read a pinned arch-clam version

What already fits: the profile resolver (`scripts/review_profile.py`) already accepts several catalogs, pins each by `catalog_id`, `catalog_version` and `content_hash`, and qualifies IDs (`core-architecture-knowledge/RULE-012`). The executor needs no change. So the cleanest seam is **a second review catalog generated from arch-clam**, pinned next to the core one.

What is needed:

1. **Something to pin.** arch-clam has no tag yet; `calm-common` is a private tarball with a SHA-256 file, built by `npm run verify`, no registry. arch-clam's TODO already lists "tag the first release". Until then there is no stable version to pin.
2. **An adapter** (Python, standard library plus the existing `jsonschema`), e.g. `scripts/calm_catalog.py import <calm-common folder> --sha256 <file> --output calm-common.catalog.json`. It would:
   - turn each control into one source (classification `compliance_control`, authority `community` or `project`, locator `urn:calm-common:<version>:controls/<path>`), one rule (statement = the control's description, evidence = its evidence-field descriptions, `automatable: false`) and a criterion per category or per dimension;
   - record the arch-clam version and tarball checksum in the catalog so the pin is traceable;
   - refuse a folder whose checksum does not match.
3. **A crosswalk file**, e.g. `review-catalog/crosswalks/calm-common-0.2.0.json`, holding section 1.1 as data: rule, control, relation (same, partial, missing). It fixes conflict C6 without a schema change and lets the resolver drop a core rule when its Same control is also in force.
4. **Applicability text.** Every arch-skills rule needs an `applicability.summary`; arch-clam controls have none ("first establish which controls apply"). The adapter can only write a generic sentence ("applies when the profile selects it"), so real applicability conditions would have to be written by hand, either in arch-clam (a new optional field) or in the crosswalk.
5. **Schema and test adjustments.** The provenance tests accept only `https://` locators already cited by a skill or `urn:arch-skills:`. A `urn:calm-common:` scheme needs a test rule. Optionally schema 1.2.0 adds an `external_ref` field to rules so the control ID travels with the rule.
6. **Script-free edition.** The Claude plugin directory edition strips scripts. There, `arch-review`, `arch-compliance` and `arch-patterns` would need plain instructions: "if a `calm-common` folder is given, read `controls/**/*.requirement.json` and `priorities.json`; otherwise use the bundled catalog." That keeps arch-clam optional.
7. **Patterns.** `arch-patterns` can read `patterns/**/*.pattern.json` for the topology of the 26 shared patterns. For the guidance, either parse `patterns/README.md` (fragile) or ask arch-clam to ship the same table as JSON.

### 2.2 To write CALM files that `calm validate` accepts

1. **A mapping reference** (in `arch-diagrams` or `arch-doc`) from arch-skills' C4 vocabulary to CALM 1.4: person to `actor`, software system to `system`, container to `service`, `database` or `webclient`, boundaries to `composed-of` and `deployed-in`, calls to `connects` with interfaces. In CALM 1.4 the protocol lives on the node's interface, not on the relationship. Every node needs `unique-id`, `node-type`, `name` and `description`; every relationship a `unique-id`.
2. **Validation in two tiers.**
   - When Node and `@finos/calm-cli` 1.78.0 are available: run `calm validate --strict -a <file>`. This is the only result that may be called "calm validate passed".
   - Otherwise: a Python check against vendored CALM 1.4 meta-schemas (license of `@finos/calm-schema` to be confirmed before vendoring) plus reference checks (every relationship points to an existing node and interface, IDs are unique). Report it as a schema check, not as `calm validate`.
3. **Patterns are closed slices.** Every arch-clam pattern fixes exact node and relationship counts (`minItems` = `maxItems`), and arch-clam's README says to validate one matching slice at a time or to create a project-specific composite pattern. A real design using outbox, publish-subscribe and idempotent consumer cannot pass `-p` against any single template. arch-skills would need either to extract a slice per claimed pattern (node IDs must equal the template's IDs, which breaks when two slices share a node such as the broker) or to generate a composite project pattern with reconciled IDs. arch-clam itself recommends the composite.
4. **Controls in the file.** Attach with `requirement-url` plus `config` (exact `control-id`, `name`, `description` constants, then `owner`, `implementation`, `evidence`), as arch-clam's guide shows. Because of C2, arch-skills must not fill evidence it does not have; see decision 5.
5. **Decorators and ADRs.** Use arch-clam's 10 decorator standards (decision review, control review, exception request, risk review and others) for records that change independently of the design, and CALM `adrs` for links to decision records.
6. **Hand-off to ArchTeller.** ArchTeller reads an architecture instance (nodes, relationships, flows, timeline) and refuses patterns. Today it ignores controls, interfaces and decorators, so they are safe to include but will not show. arch-skills should hand it the instance file, never a pattern.
7. **Evidence locators.** arch-skills' DAP locators (`file.json#/pointer`) work on CALM JSON as they are, so a CALM file can be cited directly as evidence in an assessment.

---

## 3. Recommended plan

1. **arch-clam: tag v0.2.0** (its own TODO), so there is a pinnable, checksummed version. Release needs your yes.
2. **arch-skills: add the adapter, the crosswalk and a fixture test** pinned to that version. No change to the core catalog, the resolver or the executor. A profile can then pin `core-architecture-knowledge` and `calm-common` together.
3. **Resolve the 7 Same pairs** (RULE-001/ARC-001, RULE-006/SEC-048, RULE-012/ARC-002, RULE-024/OPS-009+SEC-040, RULE-026/PERF-001+002, RULE-028/SEC-039, RULE-029/ARC-015): when calm-common is pinned, the control is used and the core rule is the fallback.
4. **Move outcome content to arch-clam, keep method in arch-skills.** The 16 method rules (edition pinning, notation, review process, selection and cost method) stay in arch-skills. The 6 outcome candidates (RULE-010 problem details, RULE-015 DORA, RULE-025 chaos experiments, RULE-030 INP, RULE-039 purchase commitments, plus "single retry owner" from RULE-022 and the three fallback limits from RULE-023 as evidence fields) could become arch-clam controls or evidence fields.
5. **Add CALM writing** to `arch-diagrams`/`arch-doc`: the mapping reference, two-tier validation, composite-pattern generation, and ArchTeller hand-off.
6. **Patterns:** `arch-patterns` reads the 26 arch-clam topologies; arch-skills keeps code-structure patterns, anti-patterns and decision areas. arch-clam could add PAT entries for choreographed saga and modular monolith, and arch-skills could add queue-based load leveling and model gateway guidance.
7. **Close the 82-control gap gradually**, starting with the 18 uncovered AI and agent controls, since `arch-ai` already has the prose.

### Decisions only you can make

1. **Where the bridge lives.** I suggest an adapter in arch-skills (the consumer converts), so arch-clam stays pure CALM and knows nothing about arch-skills. The other way is for arch-clam to export a review catalog in its build.
2. **What arch-clam's P1/P2/P3 mean to arch-skills (C1).** I suggest generating a starting profile from `priorities.json` that you then adjust, so strictness stays in profiles as arch-skills intends. The other way is to treat the priorities as binding.
3. **Which side wins for the 7 Same pairs.** I suggest arch-clam wins when pinned, with the core rule as fallback.
4. **Which outcome rules move to arch-clam** (the 6 candidates in step 4), or whether they stay in arch-skills.
5. **Evidence in design-time CALM files (C2).** Either a marked placeholder convention (for example `pending:` plus a reason, which arch-skills then treats as `unknown`), or keep controls out of the CALM file until real evidence exists and track selection in the arch-skills worksheet. I lean to the second, since the first validates and looks like evidence.
6. **One review-record format (C3).** I suggest the arch-skills assessment as the source, with arch-clam decorators as an export view: pass to met, fail to not-met, unknown to pending, and not-applicable only when the request authorized it.
7. **Composite designs.** Slice validation or a generated composite project pattern. I suggest the composite, as arch-clam's README recommends.
8. **Node.js.** Whether arch-skills may call the CALM CLI when present, with the Python schema check as fallback, and whether vendoring the CALM 1.4 meta-schemas is acceptable once their license is confirmed.

---

## Method and limits

- The rule-to-control mapping was done by reading every rule statement and every control's description and evidence fields. It is a judgment, not a computed match, and an architecture owner should check the Partial rows.
- The "prose in skills" column in 1.2 comes from a keyword search across the skill files. It shows where a topic is mentioned, not whether the guidance is complete or correct.
- Counts are from main on 30 December 2026 (arch-clam `26e9e0e`, arch-skills `2a62d93`). Open pull requests could not be listed from this session.
