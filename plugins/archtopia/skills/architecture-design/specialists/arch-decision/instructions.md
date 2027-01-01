---
name: arch-decision
description: Drive structured architecture decision-making using Decision Analysis and Resolution (DAR) methodology. Combines ADR documentation with weighted scoring, gate criteria, sensitivity analysis, and a criteria library for common technology selections. Use when making architecture decisions, selecting technologies, evaluating build vs buy, choosing cloud services, or performing structured trade-off analysis.
---

# Architecture Decision Analysis

Structured decision-making for architecture and technology choices.

## Decision options catalog versus ADR records

For reusable architecture evaluation profiles, define a **decision area** with
stable ID, description, scope, mutually exclusive options and an explicit
`not_applicable` choice when justified. A profile selects at most one expected
option per area and separately specifies the rule's enforcement. Relevant areas
include architecture topology (modular monolith/microservices), interaction model
(synchronous/asynchronous/hybrid), data ownership, consistency strategy,
deployment model, resilience approach and tenancy/isolation. These are examples,
not mandatory defaults. Split orthogonal properties into different areas; do
not misclassify event-driven interaction as an alternative to microservices.

A catalog option is **not** an ADR. An ADR is the scoped record of a particular
candidate's decision, rationale, alternatives, dependencies, consequences and
human disposition. Compare an actual choice with a configured expected option
only when its applicability is established; present deviations with evidence,
risk and trade-offs rather than automatically claiming design inferiority.
Hard governance constraints remain eligibility gates, never weighted preferences.

## Controls from the catalog

The catalog holds controls with an ID, a requirement, checks and a source.
Use them for a design and for a review, so that the advice can be checked.

1. Read `../../catalog/by-skill.md`, the row `arch-decision`. It names the groups and says how many to load.
2. Pick the groups from the subject of this decision, not from habit.
3. Open the index of each group. Name the ID, the requirement and what the evidence shows.
4. In a design, tie each control to a gate or a criterion, and to the alternatives that it touches. In a review, give one of the
   four answers `pass`, `fail`, `unknown` or `does not apply`. No evidence means `unknown`, not `fail`.
5. Where the index says "own rule", say that the control is a rule of this library and not an outside standard.
6. When no control fits, write the finding without an ID. Never make up an ID.

The same row names patterns. A pattern is a choice, not a duty. It can be an alternative in the comparison.
When one fits, name its ID, its cost and what has to be verified beyond the diagram.

If the catalog is missing, go on with this file and say that no control was looked up.

## Workflow

```
1. Frame Decision → Statement, scope, constraints, owner, deadline
2. Define Gates → Pass/fail knockout filters
3. List Alternatives → Viable options and a defer/status-quo baseline when meaningful
4. Score Criteria → Weighted matrix (weights sum to 100, scale 0-5)
5. Evaluate Matrix → Draft scores with rationale
6. Sensitivity Check → Test ranking stability
7. Recommend → Summary with tradeoffs and risks
8. Document → Generate DAR/ADR document
```

## Modes

| Mode | Use When | Criteria | Alternatives |
|------|----------|----------|--------------|
| **Expedited** | Low-stakes, reversible, single owner | 2-4 | 2-3 |
| **Formal** | Architectural, costly to reverse, multiple stakeholders | 3-7 | 2-5 |

## Stage 1: Frame the Decision

Capture before anything else:

| Field | Description |
|-------|-------------|
| **Decision Statement** | One clear sentence: "We need to decide..." |
| **Scope** | In scope / out of scope |
| **Constraints** | Hard limits that cannot change |
| **Assumptions** | Believed true but could be wrong |
| **Decision Owner** | Who makes the final call |
| **Approver(s)** | Who must sign off |
| **Deadline** | When decision must be finalized |
| **Review Triggers** | Conditions requiring revisiting |

## Stage 2: Gate Criteria (Knockout Filters)

Define binary eligibility conditions, but record evidence as pass, fail or unknown. A failed gate excludes the alternative; an unknown gate keeps it provisional and ineligible for a final recommendation until resolved.

- Any number of gate criteria is allowed, including zero when no knockout constraint applies
- Must be strictly binary: "Must X" or "Must not X"
- Apply every relevant gate to every alternative. Mark a gate not applicable only with a reason and authority.

## Stage 3: List Alternatives

Enumerate a manageable set of viable alternatives. Include a do-nothing/defer baseline when meaningful; otherwise explain why it cannot meet the need. Respect an explicitly constrained candidate set.

Apply gate checks and eliminate failing alternatives.

## Stage 4: Scored Evaluation Criteria

**Rules:**
- Weights must sum to exactly 100
- Each criterion defines its 0 (not met) through 5 (best) anchors
- Missing evidence is unknown, not an observed zero; keep provisional scores
  and uncertainty separate and resolve decision-critical gaps before acceptance
- Check for overlapping criteria

**Scoring Scale:**

| Score | Meaning |
|-------|---------|
| 0 | Does not meet criterion at all |
| 1 | Poor - significant gaps |
| 2 | Below average - notable limitations |
| 3 | Acceptable - meets basic requirements |
| 4 | Good - exceeds requirements |
| 5 | Excellent - best possible |

**Confidence Rubric (Formal mode):**

| Level | Definition |
|-------|-----------|
| **High** | Measured data, benchmarks, production experience |
| **Medium** | Vendor docs, limited experience, community consensus |
| **Low** | Expert judgment only, assumption, extrapolation |

Flag: Low confidence + weight >= 20 → Consider spike/PoC before committing.

## Stage 5: Evaluate Matrix

**Formula:**
```
weighted_score = (weight / 100) × score
total_score = Σ weighted_scores [max = 5.00]
```

Proactively draft proposed scores. Present full matrix for user review.

Keep hard constraints out of the weighted score: a mandatory requirement is a
gate, not a preference. Record the evidence, confidence, assessor and date for
each score, and separate measured facts from assumptions and vendor claims.

## Stage 6: Sensitivity Check

1. Identify two highest-weight criteria (W1, W2)
2. Transfer a stated number of percentage points between criteria, bounded by available weight and preserving a total of 100. If using fractions internally, convert consistently.
3. Recompute totals using the same eligible alternatives and check ranking stability
4. Report ranking reversals and the decision-specific meaningful score gap; adopt its threshold with the decision owner rather than assuming a universal 0.5 cutoff.

## Stage 7: Recommendation

- Recommended alternative with scores + rationale
- Key tradeoffs vs. second-ranked alternative
- Risks and mitigations
- Assumptions that would invalidate decision
- Review triggers

## Stage 8: Document

Generate complete DAR/ADR document using templates:
- For DAP work, use `assets/dap-adr-template.md` and `../../framework/contribution-contract.md`. Record the baseline revision, REQ/CON/DES/VER links, evidence, human authority and supersession. An option ranking is not approval.
- `assets/dar-document.md` - Formal mode template
- `assets/dar-expedited.md` - Expedited mode template
- `assets/adr-template.md` - MADR ADR template

## Pre-Document Validation

- [ ] Weights sum to exactly 100
- [ ] Scored alternatives passed gates; excluded and provisional options remain documented
- [ ] Matrix completeness and arithmetic validated; calculate totals before display rounding
- [ ] Recommendation matches highest score (or override documented)
- [ ] Low-confidence + high-weight scores flagged
- [ ] Sensitivity check completed
- [ ] No overlapping criteria

Check the arithmetic step by step and show the working. Do the same with a matrix that somebody else made, before you judge its result: add the weights yourself, and do not trust a printed total of 100.

1. Add the weights. They must give exactly 100. If they do not, name the sum: every total is then wrong, even when each product is right.
2. Check that each scored alternative has one score from 0 to 5 for each criterion.
3. For each alternative, multiply each weight by its score, add the results and divide by 100.
4. Rank by the totals before rounding. Round only what is displayed, half up to two decimals.
5. For each sensitivity scenario, write the new weights, check that they give 100, and repeat steps 3 and 4.

Right arithmetic does not verify the evidence and does not approve a choice.

## Criteria Library

See `references/criteria-library.md` for reusable evaluation bundles:
- Cloud Service Evaluation
- Open Source Library Selection
- Build vs Buy
- Infrastructure & Tooling Selection
- Security Tool Selection

## Facilitation Rules

1. One stage at a time
2. Validate at each stage
3. Propose drafts, don't just ask
4. Flag problems immediately
5. Be concise in conversation
6. Never force a recommendation
7. Verify your own math

## Examples

- Choose between PostgreSQL and DynamoDB for a new order service using a weighted matrix.
- Run a build-vs-buy analysis for an internal feature-flag platform.
- Document an expedited decision to adopt a logging library with a lightweight DAR.

## Common Gotchas

- Do not let one stakeholder's preferred option drive the criteria weights; set weights before scoring.
- Overlapping criteria double-count the same concern and skew totals.
- A close ranking needs sensitivity and uncertainty analysis against an explicitly adopted decision-specific threshold.
- A precise-looking score does not create certainty; preserve dissent, evidence gaps and the trigger for revisiting the decision.

For uncertainty, use `references/decision-deep-dive.md`.


### Editions and dates

These were looked up on 2027-01-01. Standards change, so check the source again
before a date or an edition decides something.

| Source | Edition seen |
|--------|--------------|
| MADR | 4.0.0, September 2024 |

## Cross-skill handoff

Consume comparable alternatives and dated evidence from the relevant specialists.
Preserve the requested greenfield/brownfield scope and candidate families; score only
the evaluated edition and deployment model. When phased adoption matters, assess initial
sufficiency, upgrade compatibility and continued-use consequences separately. Give arch-doc the proposed decision and evidence, arch-governance the required disposition, and
arch-fitness only accepted measurable constraints.

## Related Skills

- **arch-doc** - ADR templates and documentation frameworks
- **arch-fitness** - Encoding decisions as automated checks
- **arch-governance** - Approval workflows and decision boards
