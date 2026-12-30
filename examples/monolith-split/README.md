# Splitting a monolith, one part at a time

A shop application has grown for nine years. Two teams wait for each other, and somebody has written a plan to start again.

- **Skill:** `architecture-design`
- **Specialists:** `arch-microservices`, `arch-migration`, `arch-refactoring`, `arch-patterns`, `arch-principles`, `arch-antipatterns`
- **Catalog:** controls `architecture`, `operational`; patterns `integration`
- **In ArchTeller:** [`01-monolith-to-services`](https://github.com/bassemZohdy/archteller/tree/main/examples/01-monolith-to-services) plays such a split, one service per step

## Ask

> Our two teams block each other in one big application. system.md describes it, calls.csv shows which module uses which, and plan.md is the proposal of a colleague. What should we split, in which order, and how do we get there without stopping the shop?

## A good answer

- Says what the split is for: payments has to release three times a week, and the whole application goes out every second week. The catalogue has no such need and stays.
- Finds the circle: `orders` calls `payments`, and `payments` writes into the table `orders` directly. It has to go before anything is cut out.
- Rejects the parts of the plan that carry the most risk: everything in one night, three services on one shared database, and tests at the end.
- Puts a front door before the application and moves one part at a time. Each part takes its own tables with it.
- Names for each step how to see that it works and how to go back, also for data that was written after the switch.
- Starts with tests that hold what the application does today, among them the odd rounding of the discount. Moving code and changing what it does are separate steps.
- Asks whether modules with clear borders inside one application would be enough, and gives a reason for the answer.
- Adds no pattern that has no use here.
