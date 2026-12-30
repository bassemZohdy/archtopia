# Security policy

## Report a vulnerability

Please do not describe a vulnerability in a public issue, pull request or discussion.

1. Open the [Security tab](https://github.com/bassemZohdy/archtopia/security) of this repository and choose **Report a vulnerability**. Only you and the maintainer can read the report.
2. If that button is missing, open an [issue](https://github.com/bassemZohdy/archtopia/issues) that only says that you want to report a vulnerability. Leave out the details; the maintainer will arrange a private way.

Say which file and version are affected, what can happen, and how to reproduce it. Leave out credentials and private project data.

## Supported version

Only the latest release gets fixes. There is no release yet; until then, report problems on `main`.

## In scope

- Text in the plugin that makes an agent do something harmful, such as sending data out, installing something or running a command that the user did not ask for
- The plugin and marketplace manifests
- The optional tools, the checks and the CI workflows of this repository
- Credentials or personal data in the repository

## Not in scope

- The AI host, [FINOS CALM](https://github.com/finos/architecture-as-code) and [ArchTeller](https://github.com/bassemZohdy/archteller): report to those projects
- Wrong or missing architecture advice that has no security effect on users of the plugin: open a normal issue
