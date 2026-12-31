# ADR-0005: The old repositories are archived only after acceptance

- **Status:** Accepted (Bassem, 2026-12-30). Copy method and waiting time follow the suggested options.
- **Date:** 2026-12-30. On 2026-12-31 Bassem confirmed that both are cleaned up when Archtopia is finished.

## Context

arch-skills has a live listing in the Claude plugin directory. The new plugin may be refused, or take long to be reviewed.

## Decision

- arch-skills and arch-clam stay as they are until the Archtopia plugin is accepted.
- Then both get a note that points to Archtopia, and are archived.
- Content is copied from a pinned commit named in each pull request. History is not imported.
- The old listing stays for 30 days after acceptance, then is delisted, before arch-skills is archived.

- Before the archive, open items are closed or moved and scheduled jobs are stopped. The [plan](../plans/PLAN.md#8-retiring-the-old-repositories) has the steps for each repository.
- arch-clam has been renamed to arch-calm. The old address still leads there.

## Alternatives

- **Archive now:** users would have nothing maintained during the review.
- **Delete them:** the records of where the content came from point to their commits, and people still install from arch-skills.
- **Import the full history:** keeps `git blame`, but brings along megabytes of generated plugin copies.
- **Rename arch-skills to archtopia:** keeps its history and stars, but the live listing depends on that repository.

## Consequences

- Until then, urgent fixes may be needed in two places. Stage 4 compares the old repositories with the pinned commits.
- For a while both plugins offer skills for the same tasks; the note tells users to remove the old one.
