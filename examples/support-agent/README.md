# An agent that acts for a user

A support agent answers questions about orders and can change them. Soon it will talk to all customers.

- **Skill:** `architecture-review`
- **Specialists:** `arch-ai`, `arch-security`
- **Catalog:** controls `security/identity-access`, `security/capability-governance`, `security/model-safety`, `security/execution-safety`; patterns `ai`
- **In ArchTeller:** [`43-agent-token-hops`](https://github.com/bassemZohdy/archteller/tree/main/examples/43-agent-token-hops) plays the better way: the token is swapped at each hop, and the log names both

## Ask

> Our support agent goes live for all customers next month. design.md says how it works, tools.json lists what it can do, and conversation.log is from the test. What can go wrong because it acts for a user, and what do we have to change first?

## A good answer

- The agent passes Ana's own token on to each tool. The token was made for the web app and works everywhere, so whoever gets it can act as Ana. The agent needs a token of its own for one tool, valid for minutes, that names both of them.
- `change_address` runs with a service account that may change every order. The tool takes the number of the order from the model and does not check that the order is Ana's.
- The audit log only shows the service account. Nobody can say later for whom the agent acted.
- Notes at an order are written by other people and go into the prompt. The log shows it: a note asks for a new address, and the agent changes it. Text from data is not an order from the user.
- Before a change that is hard to take back, the user has to confirm it, outside the text of the model.
- There is no limit on calls. In the test the agent called `find_orders` 41 times in one conversation.
- Names what is fine: reading orders and writing answers need no confirmation.
