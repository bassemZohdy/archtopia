# ADR-0002: The catalog ships as plain files with small indexes

- **Status:** Accepted (agreed with Bassem, 2026-12-30). The parts marked *Proposed* became final with the plan, the same day.
- **Date:** 2026-12-30

## Context

arch-clam ships its catalog as a private npm package, `calm-common`. A text-only skill cannot depend on npm. The catalog is about 500 KB, and its controls guide alone is 65 KB: too much to load for one question.

## Decision

- The CALM JSON files ship unchanged in the plugin. IDs, priorities and file names are kept.
- `calm-common` is not carried over as it is.
- *Proposed:* three levels. One main index, one index per group with the requirement and its evidence checks, and the JSON file. Skills stop at the second level unless they write or check CALM.
- *Proposed:* the indexes are generated from the JSON files. CI fails when they are stale or too large.
- *Proposed:* one file says which skill loads which groups.

## Alternatives

- **An npm package:** versioned for services, but needs Node. It can be added later from the same files.
- **Markdown only:** smaller, but `calm validate` and CALM files need the schemas.
- **A copy of the needed controls in each specialist:** fast to load, but the copies drift apart.

## Consequences

- The JSON files stay the only source; nobody edits an index.
- Projects that use `calm-common` 0.2.0 keep their tarball and get no updates.
