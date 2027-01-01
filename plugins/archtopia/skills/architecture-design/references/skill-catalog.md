# The specialists in detail

`SKILL.md` lists all of them with one line each. Read this page when a request fits
several, or uses other words. Each specialist is in `../specialists/<name>/`; start
with its `instructions.md`. What each one takes from the catalog of controls and
patterns stands in `../catalog/by-skill.md`.

For each entry: purpose, triggers (when to select), inputs it needs, outputs it
produces, and supporting inputs. "Partial" marks overlap-only coverage — document the
limitation when relying on it.

Dependencies describe useful evidence, not steps that must run or a fixed
order. Existing artifacts can supply an input. Identify cross-cutting concerns
during requirements and refine them iteratively; do not defer security, metrics
or fitness criteria until the design is final. Report a specialist
that is missing.

## Architecture Discovery

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-reverse | Recover the architecture from code and technical evidence, whether the code is finished, half built or just started | Existing code that nobody can explain, that drifted from its documents, or that is still being built | The code at a named revision, and deployment files if there are any | Parts and links with a place in the files, how each is known and how far it is built, views, open questions | arch-diagrams, arch-doc; architecture-review only for independent quality |
| arch-interview | Elicit architecture or governance knowledge from people | Architecture discovery or governance profile onboarding | Interview mode, participant, scope, sources, authority | Structured draft architecture or governance records, questions and approval gaps | architecture-design for lifecycle; arch-governance for authority |

## Design & Structure

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-patterns | Architecture style selection (clean, hexagonal, layered, vertical slice, modular monolith, microservices, actor, cloud patterns) | Style undecided or must be validated | Requirements, QA priorities, constraints | Style recommendation + trade-offs | QA priorities |
| arch-principles | Design principles (SOLID, GRASP, coupling/cohesion, CAP, DRY/KISS/YAGNI) | Boundary or design-quality judgment needed | Proposed structure | Principle evaluation, violation risks | arch-patterns |
| arch-antipatterns | Anti-pattern detection (big ball of mud, god object, leaky abstractions) | Modernization, review, or legacy context | Existing/proposed structure | Anti-pattern findings, containment options | arch-principles |
| arch-ddd | Domain modeling, bounded contexts, aggregates, domain events | Non-trivial business domain | Functional requirements, domain vocabulary | Domain model, context map | Requirements analysis |

## Application & Integration

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-microservices | Service boundaries, communication, gateway, mesh, testing strategy | Microservices or service decomposition in play | Domain model, scale, team structure | Service decomposition, communication patterns | arch-ddd, arch-patterns |
| arch-api | API design (REST, gRPC, GraphQL, gateway, versioning) | External or internal APIs required | Service boundaries, consumers | API contracts, versioning policy | arch-microservices or arch-patterns |
| arch-integration | Messaging, brokers, sync/async integration, anti-corruption layers | System-to-system integration | Existing systems, integration requirements | Integration patterns, broker choices | arch-patterns |
| arch-event | Event-driven design, event sourcing, CQRS, outbox/inbox | Async, streaming, or event-sourced requirements | Integration needs, consistency requirements | Event model, consistency strategy | arch-integration, arch-data |
| arch-frontend | Frontend architecture, micro-frontends, UI composition | Non-trivial UI surface | UX requirements, team structure | Frontend structure, composition approach | arch-api |

## Data

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-data | Data architecture: storage selection, sharding, replication, caching, consistency | Persistent state, data ownership, residency | Data requirements, scale, consistency needs | Data ownership map, storage decisions | arch-ddd, arch-patterns |

## Quality & Cross-Cutting

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-security | Threat modeling, security controls, secrets, supply chain | Any trust boundary; always for regulated/customer-facing | Architecture shape, data classification | Threat model, security controls | Initial assets/trust boundaries; refine with deployment |
| arch-compliance | Regulatory compliance, data residency, auditability | Regulated industry or stated compliance constraints | Compliance requirements, data flows | Compliance controls, residency design | arch-security |
| arch-resilience | Availability, idempotency, circuit breakers, back-pressure, DR | Availability/recovery requirements exist | Failure scenarios, RTO/RPO | Resilience patterns, recovery design | Deployment architecture |
| arch-perf | Scalability, caching, concurrency, capacity | Scale or latency requirements | Expected scale, load profile | Scaling strategy, capacity plan | Deployment architecture |
| arch-observability | Logging, metrics, tracing, monitoring | Any production system | Critical flows, SLOs | Observability design | Deployment architecture |
| arch-test | Test strategy, testability of architecture | Production or mission-critical | Architecture shape | Test strategy, quality gates | Application design |
| arch-usability / arch-accessibility | UX quality, accessibility standards | Any human-facing interface, including internal tools | User requirements | Usability/accessibility requirements & checks | Requirements analysis |

## Platform & Delivery

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-cloud | Cloud-native design, serverless, managed services, Azure guidance | Cloud or hybrid deployment | Environment constraints, workload profile | Cloud architecture, service selection | Style + scale known |
| arch-devops | CI/CD, containers, Kubernetes, IaC, GitOps | Any deployable system | Deployment environment, team maturity | Delivery pipeline, platform design | arch-cloud or environment known |
| arch-cost | Cost modeling, FinOps | Budget constraints or cloud deployment | Deployment + scale design | Cost model, optimization options | arch-cloud, arch-devops |

## AI

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-ai | LLM/agent architecture, RAG, MCP, evaluation, AI safety | AI/LLM features in scope | AI requirements, data context | AI architecture, model/integration choices | arch-data, arch-security |

## Documentation & Modeling

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-diagrams | Diagram-first architecture views and diagram-as-code | A diagram is the primary deliverable or cross-view consistency needs review | Named baseline, viewpoint, audience, source evidence | Editable diagram source, rendered view when requested, assumptions and validation findings | arch-doc for broader documents; relevant domain specialists for semantics |

## Lifecycle & Governance

| Specialist | Purpose | Select When | Needs | Produces | Dependencies |
|-------|---------|-------------|-------|----------|--------------|
| arch-migration | Strangler fig, modernization sequencing | Modernization/migration initiatives | Current state, target state, constraints | Migration roadmap, increment plan | arch-patterns, arch-antipatterns |
| arch-refactoring | Safe code-level restructuring toward target design | Modernization with existing codebase | Current structure, target pattern | Refactoring sequence | arch-test; arch-migration only for system/data cutover |
| arch-decision | Structured trade-off analysis, ADRs | Significant or contested decisions (always on conflict) | Decision statement, options, criteria | ADRs, decision rationale | Any specialist output |
| architecture-readiness (a skill of its own) | Which readiness gates a baseline meets: completeness, links and evidence | Somebody has to rely on the records | A frozen baseline with a revision, its settings and evidence | Gates that are met, not met or unknown, points per dimension, what blocks | Records with a revision |
| arch-doc | C4, arc42, ISO 42010, documentation automation | Documentation deliverable required (default: yes) | Synthesized architecture | Architecture documentation set | Synthesis complete |
| architecture-review (a skill of its own) | How good a design is, by its material | Before building, or when a design is in doubt | The design at a named revision | Findings with evidence, risks, open points | A draft or an existing design |
| arch-fitness | Fitness functions, architecture rules in CI | Evolutionary governance requested | Validated architecture | Executable architecture rules | Proposed constraints or existing baseline |
| arch-metrics | Architecture metrics and measurement | Maintainability governance requested | Codebase/architecture access | Metric baselines, thresholds | Proposed constraints or existing baseline |
| arch-governance | Standards, guardrails, technology governance | Enterprise standards in play | Org standards, constraints | Governance model | — |
| arch-features | Feature flags and progressive delivery | Progressive rollout requirements | Delivery strategy | Feature management design | arch-devops |

## Other words for the same thing

Use this when a request names a topic and not a specialist:

- requirements-analysis → the interview of architecture-design; arch-interview for talks about an architecture or its governance
- domain-modeling → arch-ddd
- architecture-style-selection → arch-patterns
- application-architecture → arch-patterns + arch-principles
- microservices-architecture → arch-microservices
- integration-architecture → arch-integration
- api-design → arch-api
- event-driven-architecture → arch-event
- workflow-orchestration → arch-event + arch-integration (partial; document limitation)
- data-architecture → arch-data
- security-architecture → arch-security
- identity-access-management → arch-security (partial; document limitation)
- cloud-architecture → arch-cloud
- kubernetes-openshift-architecture → arch-devops
- reliability-resilience → arch-resilience
- scalability-performance → arch-perf
- observability → arch-observability
- devsecops-cicd → arch-devops (+ arch-security for DevSecOps controls)
- cost-architecture → arch-cost
- compliance-data-residency → arch-compliance
- ai-llm-architecture → arch-ai
- architecture-decision-records → arch-decision
- architecture-documentation → arch-doc
- architecture-diagrams → arch-diagrams
- diagram-as-code → arch-diagrams
- architecture-review → the skill architecture-review
- architecture-reverse-engineering → arch-reverse
- code-to-architecture → arch-reverse + arch-diagrams
- architecture-discovery-interview → arch-interview
- architecture-governance-interview → arch-interview + arch-governance
