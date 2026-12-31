# ADR-0005: The old repositories are retired only after acceptance

- **Status:** Accepted (Bassem, 2026-12-30). Copy method and waiting time follow the suggested options.
- **Date:** 2026-12-30. Changed by Bassem on 2026-12-31: arch-clam, now called arch-calm, is deleted instead of archived.

## Context

arch-skills has a live listing in the Claude plugin directory. The new plugin may be refused, or take long to be reviewed.

## Decision

- arch-skills and arch-clam stay as they are until the Archtopia plugin is accepted.
- Then both get a note that points to Archtopia.
- arch-skills is archived.
- arch-calm is deleted by Bassem, after its catalog, license and full history are copied here and checked, and the source records point to that copy.
- Content is copied from a pinned commit named in each pull request. The history of arch-calm is kept on a branch of its own. The history of arch-skills is not imported.
- The old listing stays for 30 days after acceptance, then is delisted, before arch-skills is archived.
- Before that, open items are closed or moved and scheduled jobs are stopped. The [plan](../plans/PLAN.md#8-retiring-the-old-repositories) has the steps for each repository.
- arch-clam has been renamed to arch-calm. The old address still leads there.

## Alternatives

- **Archive now:** users would have nothing maintained during the review.
- **Delete arch-skills too:** people still install from it.
- **Archive arch-calm:** needs no copy of the history, but leaves a second place with the same catalog.
- **Import the full history of arch-skills:** keeps `git blame`, but brings along megabytes of generated plugin copies.
- **Rename arch-skills to archtopia:** keeps its history and stars, but the live listing depends on that repository.

## Consequences

- Until the acceptance, urgent fixes may be needed in two places. Stage 4 compares the old repositories with the pinned commits.
- For a while both plugins offer skills for the same tasks; the note tells users to remove the old one.
- After the deletion, both addresses of arch-calm are dead. GitHub can restore it for 90 days.
