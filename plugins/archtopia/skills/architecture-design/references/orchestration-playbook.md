# Working with several specialists

Read this when a design needs more than one specialist. A specialist is a file in `specialists/`, read by whoever does the work. "Give it" below means: have this at hand before you answer in its place, or pass it on if the host lets another agent do the work.

## What goes in and what comes out

### What each specialist needs

| Input | Description |
|-------|-------------|
| Problem summary | 2-4 sentence architecture problem statement |
| Relevant requirements | Only the requirements in this specialist's scope |
| Relevant constraints | Technical, organizational, regulatory constraints that bind it |
| Existing decisions | Approved decisions it must respect |
| Specific questions | The exact questions that it must answer |
| Controls and patterns | The IDs chosen from the catalog for this topic, see `catalog/by-skill.md` |
| Expected output | The return structure below |
| Allowed proposals | Decisions that it may propose |
| Protected decisions | Decisions it must NOT override |
| Dependencies | Which earlier answers it builds on |
| Evidence required | Rationale or sources expected for its recommendations |

### What each specialist returns

| Field | Description |
|-------|-------------|
| Findings | What it discovered about the problem |
| Recommendations | Proposed design, tied to requirements |
| Alternatives considered | At least one where the choice is non-obvious |
| Trade-offs | Cost/benefit of the recommendation |
| Assumptions | Everything it assumed beyond the shared context |
| Risks | What could make the recommendation fail |
| Dependencies | What it needs from other specialists |
| Controls | Each chosen control by ID: met, not met or open, and what shows it |
| Proposed decisions | ADR proposals for the configured human authority; not agent approvals |
| Baseline and links | Revision, relevant requirements, design elements and decisions, and what else is touched |
| Verification | How it will be checked: method, limit for passing, owner, and whether it is planned or done |
| Evidence | Places in the sources, their revisions, what is uncertain, and open questions |
| Review needs | Required human dispositions, authority, exceptions and next action |
| Conflicts | Where it disagrees with existing decisions |
| Open questions | What remains unresolved |
| Confidence | High / Medium / Low, with reason |

Do not use an answer that is generic (not tied to the shared context), contradictory, unsupported or off-scope. Name what is wrong with it and work on that point again.

## Conflict-Resolution Policy

Resolve mandatory constraints first. The ordering below is a starting aid for
remaining trade-offs, not a universal policy: an adopted hard budget is also an
eligibility gate, and the decision owner sets preference priorities.

Suggested discussion order:

1. Binding legal, regulatory, security, and safety constraints (eligibility gates)
2. Confirmed user requirements; resolve conflicts through authorized clarification
3. Business-critical quality attributes
4. Existing enterprise standards
5. Operational feasibility
6. Simplicity and maintainability
7. Cost
8. Technology preference

For every conflict, record:

```
### Conflict: [short title]
- Position A: [specialist] recommends [X] because [rationale]
- Position B: [specialist] recommends [Y] because [rationale]
- Root cause: [why they conflict]
- Resolution: [decision] per priority [N from list above]
- Rejected: [alternative] — consequences: [what we give up]
- ADR: [link/id if significant]
```

Significant conflicts (style, boundaries, data ownership, security posture,
build-vs-buy) always produce an ADR via arch-decision.

## Overengineering Controls

Prefer the simplest architecture satisfying confirmed requirements and quality
attributes. Before adding any component, platform, abstraction layer, framework,
gateway, broker, workflow engine, service mesh, database, or agent, verify:

- Which confirmed requirement requires it?
- Which identified risk does it mitigate?
- Why can no existing component satisfy it?
- What is its operational cost (people, tooling, on-call)?
- What are its failure modes?
- What are the replacement/migration implications?

Reject components with no measurable architectural value. No future-proofing
abstractions without a realistic, named change scenario.

## Checks before the end

Go through all of them before you write the final document. A point that is still open is named in the document, not ticked.

- [ ] Every functional requirement is addressed by at least one component
- [ ] Every critical quality attribute is addressed and measurable
- [ ] Every component has a single clear responsibility
- [ ] Service/module boundaries are justified (not arbitrary)
- [ ] Data ownership is explicit per store
- [ ] Integration patterns are consistent (no random sync/async mixing)
- [ ] Security controls cover all major trust boundaries
- [ ] Every chosen control of the catalog is met, or stands in the open points with its ID
- [ ] Failure scenarios and recovery behavior are defined
- [ ] Deployment and operational responsibilities are assigned
- [ ] Observability covers all critical flows
- [ ] Technology choices are mutually compatible
- [ ] No selected technology violates a stated constraint
- [ ] No major decision is implicit
- [ ] Complexity is proportional to the problem
- [ ] The architecture can be delivered incrementally
- [ ] Open questions and assumptions are visible in the output

If a check fails, go back to the specialist whose topic it is and correct that point. Then look again at everything that depends on it. Never reuse an approval that was given for an older revision.

## Final Synthesis Rules

- One document, one voice. Normalize terminology across all specialist outputs
  (pick one term per concept and use it everywhere).
- Remove duplicated recommendations; keep the strongest rationale.
- Every section must trace back to requirements, quality attributes, or constraints.
- The selection table (concise version) goes in an appendix when useful.
- Verify the final document against the original request before delivery.

## Failure and Fallback Behavior

**A specialist's file is missing:**

1. State which capability is missing.
2. Look in `references/skill-catalog.md` for one that covers part of it.
3. Use that one, and name in the result what it does not cover.
4. Otherwise do a basic analysis yourself, and call it that.
5. Mark the affected area "requires specialist review" in the final document.

**There is no time or room to read all of them:**

1. Read the ones for the highest risks first.
2. List the others that should be read, with the question for each.
3. Do not claim that they took part.
4. Go on with what is known, and mark the sections that are provisional until their specialist was read.
