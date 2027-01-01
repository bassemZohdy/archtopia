# Report on the nightly look at the sources

Work package: WCH-2. This is **the first part**, written on 2027-01-01. The count of the nights follows from 2027-01-14.

## What a model step would need

**GitHub's own models are gone.** GitHub [retired GitHub Models](https://blog.github.com/changelog/2026-07-30-github-models-is-now-retired/) on 2026-07-30, with its interface for programs. Read on 2027-01-01 as an excerpt in a search result, not as the whole page.

- So the way without a secret, which the [plan](../plans/PLAN.md#nightly-look-at-the-sources) left open, does not exist any more. The weekly job of arch-skills could not use these models either.
- GitHub's action [`ai-inference`](https://github.com/actions/ai-inference) now works only with Copilot. Its example takes a personal token from a stored secret.
- **For OWN-18 this leaves:** a login or key as a secret, or no model step. Without one, a person, or a session that Bassem starts, reads the list of news now and then. That needs no secret in the repository.
- How many runs a month it would take: unknown until the nights are counted.

## First scheduled night

The [run of 2027-01-01](https://github.com/bassemZohdy/archtopia/actions/runs/53113721421) succeeded.

- It was planned for 01:23 UTC and started at 08:33 UTC.
- All 16 sources were read. Five entries were new: two releases of FINOS CALM, and three changes to the OWASP cheat sheets. Only the titles were looked at.
- In the 30 days before, three sources had most of the entries: Azure Architecture Center 29, the OWASP cheat sheets 20, and FINOS CALM and the AWS blog 10 each. Some feeds hold only their newest entries, so the real number may be higher.
- The NIST news feed has an entry with a date in the future, 2027-02-24. It does no harm: the script goes by the entry and not by its date.

## More sites

Two candidates could be read on 2027-01-01. None is on the list yet, because Bassem decides that (OWN-18).

| Candidate | Who writes | How often | Feed | Terms | Kind | Assessment |
| --- | --- | --- | --- | --- | --- | --- |
| [MITRE ATLAS](https://github.com/mitre-atlas/atlas-data), attacks on AI systems | MITRE | About once a month. Newest: v2026.12, 2026-12-23 | [Atom](https://github.com/mitre-atlas/atlas-data/releases.atom), works | Not read | Official | **Suggested.** Little noise, and it fits `arch-ai` and `arch-security`. Neither names it today |
| [Anthropic engineering](https://www.anthropic.com/engineering) | The vendor's engineers | Four entries in October and November 2026, none seen for December | None seen | Not read | Official only for its own products | Not now: without a feed the script cannot read it |

**Out of reach.** The network of the cloud session refuses these hosts, so nothing about them is checked here. This says nothing about the sites.

| Group | Sites |
| --- | --- |
| News and practice | InfoQ, Thoughtworks, CNCF, Kubernetes, ACM Queue, Simon Willison |
| Official, security and law | NCSC (UK), CISA, ENISA, European Commission on the AI Act, OpenSSF, Cloud Security Alliance |
| Research | SEI at Carnegie Mellon, arXiv, Google Research |
| Vendors | Google Cloud Architecture Center, OpenAI, Microsoft ISE |

What the plan says about InfoQ, Gartner and X is from 2026-12-31 and was not checked again.

## Still open

- How many nights had news, how many entries could matter for the content, and which sources failed or only made noise.
- How often several sources had the same topic, and whether the limits still fit.
- The sites that were out of reach. They need a session whose network allows them, or a look by a person.
