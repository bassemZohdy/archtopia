# Examples

How Archtopia is used, from the request to what a good answer contains. The systems, people and figures are made up.

**There are no answers yet.** The skills are still placeholders. Real answers follow when the skills are finished, with their date and the version of the plugin.

| Example | You want to | Skill |
| --- | --- | --- |
| [Online shop](online-shop/README.md) | Turn an idea into a design, with decisions, a diagram and a CALM file | `architecture-design` |
| [Monolith split](monolith-split/README.md) | Split a grown application step by step | `architecture-design` |
| [Garage change](garage-change/README.md) | Change an approved design when a rule changes, and know what the old approvals are worth | `architecture-design`, `architecture-readiness` |
| [Nightly to live](nightly-to-live/README.md) | Get from a nightly load to live data | `architecture-design` |
| [Half-built project](half-built-project/README.md) | Understand code that nobody can explain | `architecture-design` |
| [Knowledge assistant](knowledge-assistant/README.md) | Go on from a project that has barely started | `architecture-design` |
| [Clinic booking](clinic-booking/README.md) | Know whether a system is safe for its users, and whether it can be handed over | `architecture-review`, `architecture-readiness` |
| [Support agent](support-agent/README.md) | Find out what an AI agent can break | `architecture-review` |
| [Price service](price-service/README.md) | Know how good a finished service is before others depend on it | `architecture-review`, `architecture-design` |
| [Cluster check](cluster-check/README.md) | Find what a security team would find | `architecture-review` |
| [Two regions](two-regions/README.md) | Check a promise about outages, and its price | `architecture-review` |
| [Safer releases](safer-releases/README.md) | Find out why releases fail, before you buy a cure | `architecture-review` |

## Try one

1. Install the [plugin](../plugins/archtopia/README.md).
2. Copy the folder `input/` of the example to an empty place and start there. The README beside it tells what to find, so leave it out.
3. Paste the request.

## What is in a folder

- `README.md`: the request, the specialists and the groups of the catalog that it needs, and what a good answer contains. That part was written before any run.
- `input/`: the files that you would have.
- `answer.md`: a real answer, once there is one.

## What is covered

A check keeps this right: the three skills, all specialists, all groups of controls and patterns, code in Java, TypeScript and Python, and code that is finished, half built or barely started.

Not each control and each pattern has an example. For instance, none is about sharding or a saga, and none writes a decorator.

## ArchTeller

[ArchTeller](https://github.com/bassemZohdy/archteller) draws architectures as moving pictures. Most examples here have a partner there that shows the same kind of system. The request and the architecture live here, the picture lives there. A file that both use is a copy that names its source commit.

The examples are not the test cases of the plugin. Those are in [`tests/evals/`](../tests/evals/README.md) and use other files.
