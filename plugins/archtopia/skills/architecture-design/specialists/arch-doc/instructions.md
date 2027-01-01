---
name: arch-doc
description: Create software architecture documentation and ADRs for systems and features. Use when documenting an existing system or new design, generating C4, arc42, TOGAF, or ISO 42010 views, or assembling diagrams into stakeholder documentation. Use arch-diagrams when the diagram itself is the primary deliverable.
---

# Architecture Documentation Generator

Generate scoped architecture documentation with diagrams. Do not label missing
or inferred sections complete. For diagram-first requests, route to `arch-diagrams`
when available; otherwise provide a bounded view and disclose missing validation.

## As-built architecture handoff

When reconstructing existing-system documentation, use `arch-reverse` for
provenance-tagged source observations and `arch-interview` for stakeholder
testimony. Record observed, inferred and unknown details distinctly, especially
for runtime deployment and historical ADR rationale.

## Patterns and CALM from the catalog

The catalog names common structures with an ID, and says what a diagram cannot show about them.

1. Read `../../catalog/by-skill.md`, the row `arch-doc`. It says what to load.
2. When a structure looks like a known pattern, name its ID and the elements that show it.
   When only a part fits, say "similar to" and name what is missing.
3. A drawn pattern does not prove that the running system has it. Say what has to be verified beyond the diagram.
4. Show a control only when the user or another specialist gave it. Keep the ID that it came with.
5. Follow `../../catalog/calm.md` only when the user wants CALM.
6. Never make up an ID.

If the catalog is missing, go on with this file and say that nothing was looked up.

## Workflow

For DAP create/update work, read `references/dap-arc42-mapping.md` and
`../../framework/contribution-contract.md`. Default to twelve arc42 sections with
REQ/CON/DES/ADR/VER links, source revisions and evidence locators. Keep the user's
chosen format for standalone documentation. Link an authorized immutable
evaluation summary in a generated appendix; never present a planned test as
delivery proof or rewrite accepted ADR reasoning. Another specialist
is in `../<name>/instructions.md`.

```
1. Determine Scope → What system/feature to document?
2. Select Framework → C4, arc42, TOGAF, or ISO 42010?
3. Gather Information → Codebase analysis, interviews, or verbal description
4. Generate Views → Architecture views with diagrams
5. Document Decisions → ADRs for key choices
6. Review & Refine → Ensure completeness and consistency
```

## Step 1: Determine Scope

Ask or infer:
- **System boundary**: What is being documented? (monolith, service, feature, platform)
- **Audience**: Developers, architects, operations, leadership?
- **Purpose**: New system design, existing system documentation, compliance, onboarding?
- **Depth**: High-level overview or detailed specification?

## Step 2: Select Framework

| Framework | Best For | Output Structure |
|-----------|----------|------------------|
| **C4 Model** | System/container/component visualization | 4 levels: Context → Container → Component → Code |
| **arc42** | Complete architecture documentation | 12 sections covering all aspects |
| **TOGAF** | Enterprise architecture, compliance | ADM phases with artifacts |
| **ISO 42010** | Standards-compliant documentation | Views and viewpoints |

### Framework Selection Guide

- **C4 Model**: Use when primary goal is visual communication of system structure. Best for technical audiences.
- **arc42**: Use for comprehensive documentation of a system. Includes requirements, constraints, risks, and cross-cutting concerns.
- **TOGAF**: Use for enterprise-level architecture or when organizational compliance is required.
- **ISO 42010**: Use when formal architecture description standards are needed.

When the user needs only a diagram or diagram-as-code review, use `arch-diagrams`
instead of loading this full documentation workflow.

Read the appropriate reference file for detailed guidance:
- `references/c4-model.md` - C4 Model with official review checklist
- `references/arc42-template.md` - arc42 template with all 12 sections
- `references/togaf-adm.md` - TOGAF Architecture Development Method
- `references/iso42010.md` - ISO 42010 views and viewpoints
- `references/adr-template.md` - MADR ADR templates and best practices

## Step 3: Gather Information

Methods (choose based on context):

1. **Codebase Analysis**: Scan repository structure, identify components, trace dependencies
2. **Verbal Description**: User describes the system; extract architecture from conversation
3. **Existing Docs**: Read README, ADRs, API specs, or previous architecture docs
4. **Interview Style**: Ask targeted questions about the system

Key information to extract:
- System boundaries and external dependencies
- Major components/services and their responsibilities
- Data flow and communication patterns
- Technology choices and constraints
- Quality attributes (performance, security, scalability)

Label information as confirmed, inferred or unresolved and record its source and
freshness. A diagram is a view of a baseline, not proof that the deployed system
still matches it; include owners and a review trigger for documentation that can
drift.

## Step 4: Generate Views with Diagrams

### Diagram Format Selection

| Diagram Type | Recommended Format | Rationale |
|--------------|-------------------|-----------|
| C4 Context | **Mermaid** | Widely supported in markdown/docs |
| C4 Container | **Mermaid** | C4 extension available |
| C4 Component | **Mermaid** | Best for technical docs |
| Sequence | **Mermaid** | Clean, readable |
| Deployment | **Mermaid** | Good infrastructure support |
| Complex Layouts | **Draw.io** | When visual editing needed |

Mermaid's C4 syntax is still marked experimental upstream. Keep it for
Markdown-embedded views, and use the PlantUML C4 templates in
`assets/plantuml-templates/` when stable rendering matters.

### Generating Diagrams

Use `assets/mermaid-templates/` for Markdown diagrams,
`assets/plantuml-templates/` when the consumer supports PlantUML, and
`assets/drawio-templates/` for editable drawings. Select only the needed template
and replace placeholders with actual system elements.

**Mermaid C4 Example:**
```mermaid
C4Context
    title System Context Diagram for [System Name]

    Person(user, "User", "Description of user")
    System(system, "System Name", "What the system does")
    System_Ext(ext, "External System", "What it provides")

    Rel(user, system, "Uses")
    Rel(system, ext, "Integrates with")
```

## Step 5: Document Decisions (ADRs)

For each significant architectural decision, reuse an existing ADR or draft a
new one using MADR. A request to document an existing system does not authorize
inventing its historical rationale or acceptance; mark these unknown.

**ADR Best Practices:**
- Store in source control (not wiki)
- Each ADR covers ONE decision
- Use present tense imperative verb phrases for naming
- Include rationale, context, and consequences
- Accepted or rejected ADRs preserve their decision history. Editorial corrections are annotated; substantive changes use a new reviewed ADR that supersedes the prior record.

**Simple MADR Template:**
```markdown
# {short title of solved problem and solution}

## Status
{Proposed | Accepted | Deprecated | Superseded by [ADR-{number}]}

## Context
{Describe the context and problem statement.}

## Decision
{Describe the decision that was made.}

## Consequences
{Describe the resulting context.}

### Positive
- {benefit 1}

### Negative
- {tradeoff 1}
```

The reference has a longer template with a comparison of the options.

**File naming:** `{number}-{verb-phrase}.md` (e.g., `001-choose-database.md`)

Read `references/adr-template.md` for complete templates and team practices. For structured trade-off analysis behind a decision (weighted scoring, sensitivity checks), use **arch-decision**.

## Step 6: Review & Refine

Checklist:
- [ ] All major components documented
- [ ] Diagrams are consistent with text descriptions
- [ ] ADRs cover key decisions
- [ ] Quality attributes addressed
- [ ] External dependencies identified
- [ ] Constraints and assumptions documented
- [ ] Source locators, freshness and unresolved questions recorded
- [ ] Named patterns have an ID from the catalog, and what a view cannot show is listed
- [ ] Views are consistent with the same named baseline and audience

## Output Formats

Generate documentation as:
- **Markdown** (default): For version control and developer tools
- **HTML**: For sharing with non-technical stakeholders
- **PDF**: For formal documentation or compliance

## Tech Stack Considerations

While framework-agnostic, adjust recommendations based on detected stack:

| Stack | Common Patterns | Diagram Focus |
|-------|-----------------|---------------|
| Web/Microservices | API Gateway, Service Mesh, Event-driven | Container + Sequence |
| Cloud-Native | Serverless, Containers, Managed Services | Deployment + Container |
| Enterprise Java/.NET | Layered, DDD, CQRS | Component + Sequence |
| Monolith | Modular, Clean Architecture | Component + Package |

## Examples

- Create a C4 context diagram for a customer onboarding platform.
- Generate an ADR for choosing PostgreSQL over MySQL.
- Produce an arc42 overview for a microservices platform with multiple teams.

## Common Gotchas

- Keep each view focused; do not cram context, container, and component detail into one diagram.
- Put long explanations into an appendix or a linked page instead of growing one document without end.
- Match the framework to the audience; do not force TOGAF or ISO 42010 when a simpler C4 set is enough.

## Further Reading

- `references/documentation-automation.md` — Documentation Automation Reference

### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| ISO/IEC/IEEE 42010 | Edition 2, November 2022 |
| TOGAF Standard | 10th Edition, 2025 Update |
| arc42 template | Unclear: the official site names version 8, another site names 9.0 of July 2025 |
| MADR | 4.0.0, September 2024 |
| Mermaid C4 syntax | Still marked experimental |

## Cross-skill handoff

Consume one named architecture baseline, decision history and specialist evidence.
Cross-check component names, IDs, protocols, trust boundaries and deployment nodes
across static and runtime views. Give architecture-review unresolved inconsistencies; link its
design findings separately from architecture-readiness process results. C4 views can populate
arc42 sections; these approaches are complementary, not mutually exclusive.

## Related Skills

- **architecture-review** - Validate and assess existing architecture documentation
- **arch-diagrams** - Diagram-first viewpoints, diagram-as-code and cross-view consistency
- **arch-decision** - Record decisions (ADRs) referenced from the documentation
- **arch-governance** - Maintain documentation as part of architecture governance
- **arch-fitness** - Encode documented decisions as automated checks
- **architecture-design** - Orchestrate end-to-end design including documentation deliverables
