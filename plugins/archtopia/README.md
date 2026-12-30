# Archtopia

Skills for software architecture: design a solution, review a design, and check what is still missing before it is built.

**This version is a placeholder in preparation.** Its three skills do no architecture work yet. They only test whether each app that loads the plugin lets one skill read the files of another.

## The three skills

| Skill | What it will do |
| --- | --- |
| `architecture-design` | Interview the people involved, then create or update a solution architecture. Also single tasks, such as a decision record or a diagram |
| `architecture-review` | Review how well a design fits its goals: patterns, quality attributes, trade-offs, risks and technical debt |
| `architecture-readiness` | Report which readiness gates an architecture baseline meets, with the evidence for each. It gives no verdict |

Install all three together. The other two skills read the shared files inside `architecture-design`.

## Install

In Claude Code:

```text
/plugin install archtopia --marketplace bassemZohdy/archtopia
```

In Codex, add the marketplace, then install `archtopia` from the plugin list:

```text
codex plugin marketplace add bassemZohdy/archtopia
```

## Test the layout

Name one skill in your request, for example: "Use the architecture-review skill and run its layout test." The skill reads one file at each folder depth and answers with the marker words that it found, or says which file it could not read. Then do the same with `architecture-readiness`.

## What the plugin runs and sends

Nothing. The plugin is text, JSON and one icon. It has no scripts, hooks or MCP servers. It sends no data and fetches nothing.

The finished skills can use two optional tools, and only when you have already installed them and your task needs them:

- `calm`, the command-line tool of the FINOS CALM project, to validate a CALM architecture file.
- `archteller`, to draw a picture of an architecture.

The skills never install or download either tool, and they work without them. This placeholder version uses neither.

## Support and license

Report problems on the [issues page](https://github.com/bassemZohdy/archtopia/issues). Licensed under MIT, see `LICENSE`.
