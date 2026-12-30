# ADR-0005: The old repositories are archived only after acceptance

- **Status:** Accepted (agreed with Bassem, 2026-12-30). Copy method and waiting time proposed.
- **Date:** 2026-12-30

## Context

arch-skills has a live listing in the Claude plugin directory. The new plugin may be refused, or take long to be reviewed.

## Decision

- arch-skills and arch-clam stay as they are until the Archtopia plugin is accepted.
- Then both get a note that points to Archtopia, and are archived.
- *Proposed:* content is copied from a pinned commit named in each pull request. History is not imported.
- *Proposed:* the old listing stays for 30 days after acceptance, then is delisted, before arch-skills is archived.

## Alternatives

- **Archive now:** users would have nothing maintained during the review.
- **Import the full history:** keeps `git blame`, but brings along megabytes of generated plugin copies.
- **Rename arch-skills to archtopia:** keeps its history and stars, but the live listing depends on that repository.

## Consequences

- Until then, urgent fixes may be needed in two places. Phase 6 compares the old repositories with the pinned commits.
- For a while both plugins offer skills with the same names; the note tells users to remove the old one.
