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
- **The list of sources is a list of trust.** It may grow to news and research, because news about architecture and AI comes almost every day. Only an official source, or several independent ones, can justify a change. X counts only as a community source, searched for chosen keywords or hashtags.
- **One topic, one analysis,** also when several sources or articles cover it.
- **Working data** may use several folders on the branch `watch-state`. It holds titles, links, dates and our own notes, never the text of an article.
- The limits are in the [plan](../plans/PLAN.md#nightly-look-at-the-sources).

## Alternatives

- **A scheduled task of a session:** easier to set up, but it works with Bassem's access to GitHub, so a page that misleads the model could reach `main`.
- **A model every night:** the standards on the list change a few times a year, so most runs would find nothing. With daily news there would be something every night, but not something that changes the content.
- **A general scan of X or the web:** a lot of text that nobody vouches for, and an open door for pages that try to steer the model.
- **State on `main`:** a commit for each night with news, between the real changes.

## Consequences

- The rule about merging is written down, but nothing technical enforces it: sessions use Bassem's access.
- The model step would need the login of a subscription or an API key as a secret in a public repository, or a model that needs none. That is open.
- Not every candidate can join: Gartner forbids robots in its terms, and X sells search through a key.
- GitHub turns the schedule off after 60 days without activity in the repository.
