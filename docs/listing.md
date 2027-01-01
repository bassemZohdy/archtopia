# Listing text

The words for the plugin directories, ready to copy. They describe the finished plugin, so **do not use them before the [check](#check-before-the-release) is done**. The [plan](plans/PLAN.md#7-publishing) has the rules behind them, and PKG-9 puts the fields into the manifests.

## Short description

For `description` in both `plugin.json` files and in `marketplace.json`:

> Text-only skills for software architecture: design a solution or recover it from code, review a design, and report which readiness gates a baseline meets. With a catalog of controls, patterns and standards that the answers can cite.

## Example prompts

At most 128 characters each. The same three stand in the README of the plugin.

1. Design the architecture for a parcel tracking service. Ask me what you need to know first.
2. Review the design in this folder. What will break first, and what should I fix first?
3. Which readiness gates does the baseline in this folder meet, and which evidence is missing?

The first one works without files. The [examples](../examples/README.md) have files for the other two.

## Claude directory

The portal reads name, description, icon and links from `plugin.json`, and the text from the README. The links are read once, when the listing is created.

**Data handling.** The wording of the answers follows [PRIVACY.md](../PRIVACY.md).

| Question | Answer |
| --- | --- |
| Does the plugin read or store personal data? | It collects and stores none. The skills tell the agent to read the files that the user points to, and these can contain personal data. They stay where the user keeps them |
| Does it send data to services other than its declared connectors? | No. It has no connectors, scripts, hooks or MCP servers |
| How long does it keep data? | It keeps none. Documents that the agent writes stay in the user's project until the user deletes them |
| Is it meant for people under 18? | No. It is a tool for people who design and build software |

**Compliance.** The contact email and the acknowledgements are for Bassem to fill in.

**Note for the reviewer,** if the form has a place for it:

> Archtopia is the successor of my plugin solution-architecture-skills, which is live in this directory. Part of the text is the same, because the skills come from there. New are the catalog of controls, patterns and standards, reverse engineering for unfinished code, and the names of the skills. It is a new submission, because the repository and folder of a submission cannot be changed. I plan to delist the old plugin 30 days after this one is accepted.
>
> The plugin is text, JSON and one icon. It runs nothing and fetches nothing. Two command-line tools, calm and archteller, are used only when the user has already installed them and wants them.

## OpenAI's directory

The fields of the `interface` block in `.codex-plugin/plugin.json`, from the [submission guide](https://developers.openai.com/plugins/deploy/submission), read on 2026-12-31.

| Field | Limit | Value |
| --- | --- | --- |
| `displayName` | 30 characters | Archtopia |
| `shortDescription` | 30 characters | Design and review architecture |
| `developerName` | 80 characters | Bassem Zohdy |
| `category` | A title from the dashboard | Developer Tools |
| `capabilities` | 20 labels, or empty | `[]` |
| `websiteURL` | Optional without an MCP server | `https://archtopia.dev`, once it is online |
| `supportURL` | Optional without an MCP server | `https://github.com/bassemZohdy/archtopia/issues`, unless OWN-9 chooses another address |
| `privacyPolicyURL` | Optional without an MCP server | `https://github.com/bassemZohdy/archtopia/blob/main/PRIVACY.md`, or the page of the site |
| `defaultPrompt` | Three, 128 characters each | The [example prompts](#example-prompts) |
| `logo`, `composerIcon` | Square, at least 48 by 48 pixels | The icon of the plugin |

The guide names Developer Tools as an example of a category. The list in the dashboard has not been seen.

`longDescription`, at most 4,000 characters:

> Archtopia helps architects, developers and tech leads with software architecture. It has three skills.
>
> architecture-design asks what is needed, then creates or updates a solution architecture. It also works out the architecture from existing code, whether the code is finished, half built or barely started. Single tasks work too: a decision record, a diagram, a threat model, a plan for a migration.
>
> architecture-review reviews a design: its patterns, quality attributes, trade-offs, risks and technical debt. Each finding names its place in your files. Where the files say nothing, the answer is "unknown" and not a guess.
>
> architecture-readiness reports which readiness gates an architecture baseline meets, with the evidence for each. It gives no verdict and changes nothing.
>
> The skills can cite a catalog of controls, patterns and standards, written in the format of FINOS CALM.
>
> Limits: the plugin is text only. It runs no code, sends no data and has no account. A model does the reading and judging, so check what matters. It does not approve a design, and it does not replace legal, security or cost experts. In Codex, only the installation was tested, not the answers.

Test cases and a video are asked only of plugins with an MCP server.

## Release notes

This sentence has to be in them (OWN-17): "In Codex, only the installation was tested, not the answers of the skills."

## Check before the release

Each claim has to match what a skill does. Nothing is ticked yet, because the skills are not finished. PKG-9 ticks a row only after somebody has looked.

- [ ] `architecture-design` interviews, creates, updates and does single tasks: ENT-3 and the suite `choice`
- [ ] It recovers an architecture from code at any stage: REV-3
- [ ] `architecture-review` names a place for each finding and says "unknown" where the files are silent: ENT-4 and the suite `review`
- [ ] `architecture-readiness` gives no verdict, changes nothing, and says that its numbers are counted: ENT-5 and the suite `readiness`
- [ ] Answers cite controls by their ID: SPC-1 and TST-7
- [ ] A control without a source is marked as an own rule: CAT-2
- [ ] A CALM file that was not validated says so: CAT-6
- [ ] The skills work without `calm` and `archteller`, and never offer to install them: CAT-6 and the text check
- [ ] Nothing runs and nothing is sent: the package check
- [ ] The installation and update commands work with the released version, in Claude Code and Codex
- [ ] The sentences about Codex and ChatGPT are still true after the try in OWN-12
- [ ] Fields, limits and questions of both directories are read again
