# ADR-0006: Python for the optional tools and CI

- **Status:** Accepted. Bassem left the choice between Python and TypeScript to the plan (2026-12-30).
- **Date:** 2026-12-30

## Context

The skills work without any script. Some checks are still better done by a program: validating the repository in CI, counting an evaluation, or checking decision math. These tools need one language.

## Decision

- Write them in Python 3.10 or later, in `tools/`, outside the plugin folder.
- They are optional for users and required only in CI. A skill never needs them, never installs them and never fetches them.
- Port the catalog tests that are in JavaScript today. Node stays only as the runtime of the CALM CLI, in CI.

## Why Python

- All helpers of arch-skills and the generator and checker of arch-clam are Python already: about 6,000 lines in arch-skills alone. Only two test files in arch-clam are JavaScript.
- Python files run as they are read. TypeScript needs a recent Node version or a compiled copy next to the source.
- The tools read JSON and Markdown and count. Nothing in them needs the Node ecosystem.

## Alternatives

- **TypeScript:** shares a runtime with the CALM CLI and ArchTeller, and could call the CALM packages directly. It would mean rewriting working code for no gain to users.
- **Both,** as today: two toolchains to keep up to date.

## Consequences

- The evaluation tool needs the `jsonschema` package. Its README says how to install it.
- Windows users may have to install Python to use the optional tools.
