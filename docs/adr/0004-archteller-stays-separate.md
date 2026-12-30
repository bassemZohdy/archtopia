# ADR-0004: ArchTeller stays separate and optional

- **Status:** Accepted (agreed with Bassem, 2026-12-30)
- **Date:** 2026-12-30

## Context

[ArchTeller](https://github.com/bassemZohdy/archteller) turns a CALM file into an animated HTML page. It is a Node program with its own releases and its own plugin.

## Decision

- ArchTeller keeps its repository, package and plugin.
- Archtopia offers it when the user wants a picture and it is installed. It never installs or downloads it.
- Without it, Archtopia draws Mermaid diagrams.
- The CALM file is the only interface between the two.

## Alternatives

- **Include it:** breaks the text-only rule and adds a build dependency.
- **Require it:** makes Node necessary for a design task.

## Consequences

- ArchTeller needs at least one flow or decision in the file, so the CALM guide has to ask for one.
- A change in ArchTeller cannot break the Archtopia plugin.
