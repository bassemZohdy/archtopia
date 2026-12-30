# ADR-0001: One repository, one text-only plugin

- **Status:** Repository and text-only rule accepted (agreed with Bassem, 2026-12-30). Layout proposed.
- **Date:** 2026-12-30

## Context

arch-skills holds 36 skills. It generates two plugins from them: a full one of 3.3 MB with Python helpers, and a script-free one for the Claude directory. arch-clam holds a CALM catalog that the skills do not use. Users of the skills should need neither Python nor Node.

## Decision

- Combine both in this repository and ship one plugin, `plugins/archtopia`, made of text, JSON and an icon.
- Python and Node are used only for validation and CI, outside the plugin folder.
- *Proposed:* the plugin folder is the source. There is no build step and no committed copy. Only the catalog indexes are generated, in place.
- *Proposed:* three public skills. The 33 specialists, the framework and the catalog live once, inside `arch-orchestrator`; the other two skills read them by relative path.

## Alternatives

- **Sources plus generated plugins,** as in arch-skills: allows several editions, but keeps copies that must be rebuilt and checked.
- **36 public skills:** each can be installed alone, but each needs its own copy of the shared files, and 36 descriptions compete for the model's choice.
- **Plugin at the repository root:** a shorter install address, but users would receive tests and docs.

## Consequences

- One text to edit, review and ship.
- `arch-review` or `arch-evaluate` installed alone has no library and must say so.
- Scores and gates that the scripts computed are gone from the skills. See decisions 3 and 4 in the [plan](../plans/PLAN.md#10-open-decisions).
