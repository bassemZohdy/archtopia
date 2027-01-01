# Archtopia

Skills for software architecture: design a solution, review a design, and see which steps are still missing before it is built. They come with a catalog of controls, patterns and standards that the answers can cite.

## The three skills

| Skill | What it does |
| --- | --- |
| `architecture-design` | Asks what is needed, then creates or updates an architecture. Also works out the architecture from existing code, and does single tasks, such as a decision record, a diagram or a threat model |
| `architecture-review` | Reviews how good a design is: patterns, quality attributes, trade-offs, risks and technical debt. Each finding names its place in your files, and says `unknown` where they are silent |
| `architecture-readiness` | Reports which readiness gates an architecture baseline meets, with the evidence for each. It gives no verdict, and it changes nothing |

Behind them stand specialists for topics such as security, data, integration, resilience, cost, accessibility and decisions. The skills read them when a task needs them. You do not have to choose one.

Install all three skills together. The other two read the shared files inside `architecture-design`.

## Try it

- "Design the architecture for a parcel tracking service. Ask me what you need to know first."
- "Review the design in this folder. What will break first, and what should I fix first?"
- "Which readiness gates does the baseline in this folder meet, and which evidence is missing?"

To be sure that a skill is used, name it:

| App | How |
| --- | --- |
| Claude Code | `/archtopia:architecture-review`, then your request |
| Claude chat and Cowork | "Use the architecture-review skill" in your request |
| Codex | `$architecture-review` in your request. Codex picks a skill by its name alone unless you change its settings, so naming it helps |
| ChatGPT | Type `@` and choose the skill |

## Install and update

In Claude Code:

```text
/plugin install archtopia --marketplace bassemZohdy/archtopia
```

In Codex:

```text
codex plugin marketplace add bassemZohdy/archtopia
codex plugin add archtopia@archtopia
```

New versions reach the marketplace of this repository first. To get one in Claude Code:

```text
claude plugin marketplace update archtopia
claude plugin update archtopia@archtopia
```

In Codex:

```text
codex plugin marketplace upgrade archtopia
codex plugin add archtopia@archtopia
```

In Codex, only the installation was tested, not the answers of the skills.

## What the plugin runs and sends

Nothing. The plugin is text, JSON and one icon. It has no scripts, hooks or MCP servers. It sends no data and fetches nothing. The app in which you use it processes what it reads, under its own terms.

The skills can use two optional tools, and only when you have already installed them and want them for your task:

- `calm`, the command-line tool of the FINOS CALM project, to validate a CALM architecture file.
- `archteller`, to draw a picture of an architecture.

The skills never install or download either tool, and they work without them. A CALM file that was not validated says so.

## What it does not do

- It does not approve a design, and it does not replace the people who are responsible for it. Laws and prices in particular need a check by somebody who knows them.
- The catalog is a set of rules for good questions, not a certification. A control without an outside source is marked as an own rule.
- Reading, counting and judging are done by a model, so check what matters. The readiness report says that its numbers are counted and not computed.

## Support and license

Report problems on the [issues page](https://github.com/bassemZohdy/archtopia/issues). Licensed under MIT, see `LICENSE`.
