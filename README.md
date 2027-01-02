# Archtopia

Architecture skills for AI agents, together with a catalog of controls, patterns and standards in [FINOS CALM](https://calm.finos.org/) 1.4. Domain: archtopia.dev, not online yet.

**Status: under construction.** The plan is final. The plugin holds the real skills and the catalog, but nothing is released. All specialists have their new texts. They have had a first round of [test runs](docs/audits/runs.md) on one model, and the trial that compares answers with and without the plugin is still to come.

Archtopia will combine two repositories, which stay in use until its plugin is accepted:

- [arch-skills](https://github.com/bassemZohdy/arch-skills): 36 portable architecture skills
- [arch-clam](https://github.com/bassemZohdy/arch-calm), now called arch-calm: 104 controls, 26 patterns, 22 standards and decorator examples

The skills will be text only: using them needs no Python, Node or CALM command line tool.

- [Plan](docs/plans/PLAN.md), with the [decisions](docs/plans/PLAN.md#10-decisions)
- [Mapping study](docs/studies/arch-skills-arch-clam-mapping-2026-12-30.md) of the two repositories
- [Lessons from the old repositories](docs/studies/lessons-from-old-repositories.md)
- [Examples](examples/README.md) of requests, with what a good answer contains
- [Tasks](TODO.md)
- [Decision records](docs/adr/)
