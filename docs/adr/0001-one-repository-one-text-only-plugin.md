# ADR-0001: One repository, one text-only plugin

- **Status:** Accepted (Bassem, 2026-12-30). The parts marked *Proposed* became final with the plan, the same day.
- **Date:** 2026-12-30

## Context

arch-skills holds 36 skills. It generates two plugins from them: a full one of 3.3 MB with Python helpers, and a script-free one for the Claude directory. arch-clam holds a CALM catalog that the skills do not use. Users of the skills should need neither Python nor Node.

## Decision

- Combine both in this repository and ship one plugin, `plugins/archtopia`, made of text, JSON and an icon.
- Python and Node are used only for validation, CI and optional tools, outside the plugin folder. Every procedure is complete in the text ([ADR-0006](0006-python-for-optional-tools-and-ci.md)).
- *Proposed:* the plugin folder is the source. There is no build step and no committed copy. Only the catalog indexes are generated, in place.
- Three public skills, unless a limitation makes 36 better. One was found: Codex CLI shows only names. So they are named after their tasks: `architecture-design`, `architecture-review` and `architecture-readiness`. This is tested in Codex before the release (decision 18 in the [plan](../plans/PLAN.md#10-decisions)). The 33 specialists, the framework and the catalog live once, inside `architecture-design`; the other two skills read them by relative path.

## Alternatives

- **Sources plus generated plugins,** as in arch-skills: allows several editions, but keeps copies that must be rebuilt and checked.
- **36 public skills:** each can be installed alone, but each needs its own copy of the shared files, and 36 descriptions compete for the model's choice.
- **Plugin at the repository root:** a shorter install address, but users would receive tests and docs.

## Consequences

- One text to edit, review and ship.
- `architecture-review` or `architecture-readiness` installed alone has no library and must say so.
- Scores are counted by the model in the open and labelled so. Only the optional tool may call a baseline ready.
