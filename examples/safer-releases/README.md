# Safer releases

One release in four breaks something. The team wants to try each release on a few users first.

- **Skill:** `architecture-review`
- **Specialists:** `arch-devops`, `arch-test`, `arch-fitness`, `arch-features`, `arch-metrics`
- **Catalog:** controls `operational`, `security/release-assurance`
- **In ArchTeller:** [`08-release-pipeline`](https://github.com/bassemZohdy/archteller/tree/main/examples/08-release-pipeline) plays how a canary stage is added

## Ask

> Every few releases something breaks. We want to add a canary: 5 % of the visitors of the web shop get the new release for ten minutes, and if there are no errors, everybody gets it. pipeline.yaml is what we have, releases.csv lists the last twelve releases, and switches.md and rules.md are from our wiki. Will the canary help? What should we do first?

## A good answer

- **Reads the figures first.** Three of twelve releases failed, which is 25 %. Two of the three broke the phone app, and the third came from an old switch.
- **This canary would have caught none of the three.** It only looks at visitors of the web shop. The app uses the same interface, and nobody tests whether the new release still fits it.
- **So first a contract test** between the interface and the app, in the pipeline before staging.
- **The canary is too small and too short.** 2,000 orders a day are about 1.4 a minute. In ten minutes, 5 % of them is less than one order. "No errors" would mean nothing. It needs more time, a larger share, or a signal that comes more often, such as failed requests.
- **The rule about layers is not checked.** The step ends with `|| true`, so it can never fail.
- **Switches:** three are older than a year and have no owner. Remove them, and give each new one an owner and an end date.
- Does not turn the figures into one score or into a comparison of people. Twelve releases are few, and the answer says so.
