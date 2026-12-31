# ADR-0007: A nightly look at the sources, in GitHub Actions and first without a model

- **Status:** Accepted for the collector (Bassem, 2026-12-31). The model step needs a separate yes.
- **Date:** 2026-12-31

## Context

The skills and the catalog rest on standards and guides that change. Bassem wants a job that looks for news every night, works out what it means for the content, and opens a pull request only when something has to change. Such a job reads text that strangers wrote, and `main` is what people install.

## Decision

- **GitHub Actions** runs it every night. The list of sources is on `main`; what was seen is on the branch `watch-state`.
- **First a collector without a model,** for two weeks. It stops when nothing is new. It has no secret and opens no pull request.
- **A model step may follow later,** after the specialists are written. The model gets saved text and the repository, but no web, no commands and no access to GitHub. A script checks which files changed and opens the pull request.
- **Pull requests of this job are never merged automatically.** Only Bassem confirms them.
- The limits are in the [plan](../plans/PLAN.md#nightly-look-at-the-sources).

## Alternatives

- **A scheduled task of a session:** easier to set up, but it works with Bassem's access to GitHub, so a page that misleads the model could reach `main`.
- **A model every night:** most sources change a few times a year, so most runs would find nothing and only use up the limit.
- **State on `main`:** a commit for each night with news, between the real changes.

## Consequences

- The rule about merging is written down, but nothing technical enforces it: sessions use Bassem's access.
- The model step would need the login of a subscription or an API key as a secret in a public repository, or a model that needs none. That is open.
- GitHub turns the schedule off after 60 days without activity in the repository.
