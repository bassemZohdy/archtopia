# CALM guide

How to write, mark and check an architecture in CALM, the Common Architecture Language Model of FINOS. This guide is for CALM release 1.4. Use it only when the user wants a CALM file, or already has one.

A CALM file describes structure. It does not say why, and it proves nothing. The design document stays the place for decisions, alternatives, risks and open controls.

## Steps

1. Choose one folder in the project for the CALM files, such as `docs/architecture/`. Write the architecture there as `<name>.architecture.json`.
2. Write nodes, relationships and at least one flow, as shown below. Use names from the project.
3. Leave out what is not known. Do not invent parts, addresses or evidence. Say in the answer what is missing.
4. Mark the file as `unvalidated`.
5. Check it with the CLI when `calm` is already installed. Otherwise compare it by hand with this guide.
6. Tell the user the status in the answer.

## A complete example

```json
{
  "$schema": "https://calm.finos.org/release/1.4/meta/calm.json",
  "metadata": {
    "archtopia": {
      "version": "1.0.0",
      "validation": {
        "status": "unvalidated",
        "reason": "calm CLI not installed",
        "calm-release": "1.4"
      }
    }
  },
  "nodes": [
    {
      "unique-id": "customer",
      "node-type": "actor",
      "name": "Customer",
      "description": "Places orders and follows them."
    },
    {
      "unique-id": "shop",
      "node-type": "system",
      "name": "Shop",
      "description": "Everything that the shop team runs."
    },
    {
      "unique-id": "order-service",
      "node-type": "service",
      "name": "Order service",
      "description": "Accepts an order and stores it with its event in one transaction."
    },
    {
      "unique-id": "order-store",
      "node-type": "database",
      "name": "Order store",
      "description": "Holds orders and the events that are not published yet."
    }
  ],
  "relationships": [
    {
      "unique-id": "customer-uses-order-service",
      "description": "Places and reads own orders",
      "relationship-type": {
        "interacts": { "actor": "customer", "nodes": ["order-service"] }
      }
    },
    {
      "unique-id": "order-service-to-order-store",
      "description": "Writes the order and its event together",
      "relationship-type": {
        "connects": {
          "source": { "node": "order-service" },
          "destination": { "node": "order-store" }
        }
      }
    },
    {
      "unique-id": "shop-parts",
      "description": "The shop consists of the service and its store",
      "relationship-type": {
        "composed-of": { "container": "shop", "nodes": ["order-service", "order-store"] }
      }
    }
  ],
  "flows": [
    {
      "unique-id": "place-order",
      "name": "Place an order",
      "description": "A customer places an order and gets its number.",
      "transitions": [
        {
          "relationship-unique-id": "customer-uses-order-service",
          "sequence-number": 1,
          "description": "Send the order"
        },
        {
          "relationship-unique-id": "order-service-to-order-store",
          "sequence-number": 2,
          "description": "Store the order and its event"
        }
      ]
    }
  ]
}
```

In `version`, write the version of the Archtopia plugin.

## Rules for the parts

| Part | Needs | Notes |
| --- | --- | --- |
| Node | `unique-id`, `node-type`, `name`, `description` | Types: `actor`, `ecosystem`, `system`, `service`, `database`, `network`, `ldap`, `webclient`, `data-asset`. Another word is allowed. Use one only when none of these fits |
| Relationship | `unique-id`, `description`, exactly one `relationship-type` | `interacts`: `actor` and `nodes`. `connects`: `source` and `destination`, each with `node`. `deployed-in` and `composed-of`: `container` and `nodes` |
| Flow | `unique-id`, `name`, `description`, `transitions` | Each transition needs `relationship-unique-id`, `sequence-number` and `description`. For an answer, add `"direction": "destination-to-source"` |

- An ID stands once in the file. Every name of a node or relationship has to exist.
- Every node is part of a relationship, and no text is empty. Otherwise the strict check fails.
- Always set `$schema` to the address in the example.
- Write flows into the architecture. The CLI does not check a flow in a file of its own.
- Do not use a relationship of the type `options`, which is how CALM writes a choice. Without a pattern, `calm validate` stops with an internal error on it. Describe the choice in the design document.

## Status

| Status | When | Extra fields |
| --- | --- | --- |
| `unvalidated` | No CLI ran, or the file changed after the last run | `reason` |
| `failed` | The CLI ran and reported errors | `cli-version`, `command`, `date` |
| `validated` | The CLI ended with exit code 0 on this content | `cli-version`, `command`, `date`, and `pattern` if one was used |

- `calm-release` stands beside every status.
- Any later edit sets the status back to `unvalidated`.
- `validated` means that the structure is correct. It is not evidence that a control is met, and not an approval.
- The mark is for the architecture. Flow, pattern and decorator files of their own have none, so name their status in the answer.
- Say it plainly: "This CALM file is unvalidated: the CALM CLI is not installed."

## Check with the CLI

Look for `calm` on the path and in `node_modules/.bin` of the project. Never install or download it, and do not start it with `npx`, which may download it.

Change to the folder of the architecture, then run:

```sh
calm --version
calm validate --strict -a order.architecture.json
```

1. Exit code 0: set the status to `validated` with the version, the command and the date. Then run the same command again, so that the marked file is the one that passed.
2. Another exit code: correct what the message names and run it again. If errors remain, set `failed` and tell the user what they are.
3. The CLI cannot run at all: the status stays `unvalidated`, with the reason.

**Run it from the folder of the architecture.** The CLI looks for relative addresses from the folder where it is started, not from the file.

## Controls

Attach a control only when there is evidence for it. Until then, list it in the design document as open. The schema asks for a reference to each piece of evidence, and an invented one would pass the check and look real.

1. Copy the requirement file of the control into the subfolder `calm/`, without changes. Keep the file name.
2. Attach it to the node, the relationship or the whole architecture that it is about.
3. Copy `control-id`, `name` and `description` word for word from the `const` values of the requirement. Fill in `owner` with a role, `implementation`, and a reference for both evidence checks. Never write secrets or personal data into them. SEC-028 asks for three numbers more.

```json
{
  "controls": {
    "security": {
      "description": "Permissions for each operation on orders",
      "requirements": [
        {
          "requirement-url": "calm/sec-004.requirement.json",
          "config": {
            "control-id": "SEC-004",
            "name": "Operation-level permissions",
            "description": "Authorize read, create, update, submit, cancel and delete independently where supported.",
            "owner": "Lead of the order team",
            "implementation": "The order service checks each operation against the permissions of the customer.",
            "evidence": {
              "permissions": "docs/security/order-permissions.md",
              "separation": "tests/security/order-permissions-report.md"
            }
          }
        }
      ]
    }
  }
}
```

The address has to be a file in the project. The CLI refuses other hosts unless the user has allowed them, and it does not read `file://` addresses.

## Patterns and standards

**Without a pattern is the normal case.** The files in `patterns/` describe one small structure each, with fixed roles and an exact number of parts. A real architecture has more parts and fails against them.

To start from one pattern, copy its file into `calm/` and run:

```sh
calm generate -p calm/transactional-outbox.pattern.json -o order.architecture.json
```

The new file then names the pattern in `$schema`. Replace that with the address in the example above, or a later check without the pattern stops. Replace names and descriptions with real ones, keep the IDs, and add the mark. Check it with `-p` and the same pattern. Without the CLI, write the parts by hand from the pattern file.

**Several patterns in one design:** only when the user asks for a check against them, write one pattern for the project.

1. Start from a copy of the first pattern in `calm/`. Give it its own `$id`, equal to the file name, and its own `title`.
2. Add the nodes and relationships of the other patterns. Where two patterns share a role, such as a broker, keep one and change the IDs in the relationships to match.
3. Set `minItems` and `maxItems` of both lists to the new numbers.
4. Check the pattern alone with `calm validate --strict -p`, then the architecture with `-a` and `-p`. The order of the parts has to be the same in both.

**Standards** ask for more information on a node or a relationship, such as an owner. Copy the file into `calm/`, and add it to that part in the pattern of the project: `"allOf": [{ "$ref": "ownership.standard.json" }]`. The address starts at the folder of the pattern. Without a pattern the CLI does not check a standard, so do not say that it did.

## Decorators

Reviews stay in Markdown. Write a decorator only when the user asks for one. For the result of a control, start from `decorators/compliance/control-review.decorator.json`:

| Review | Decorator |
| --- | --- |
| pass | `met` |
| fail | `not-met` |
| unknown | `pending` |

`not-applicable` needs a reason and a person who decided it, so write both into the review. Copy the standard of the decorator into `calm/`, point `$schema` and `target` to the files in the project, and name existing IDs in `applies-to`. The CLI cannot check a decorator file: compare it by hand with its standard, and say so.

## A picture

- When the user wants an animated picture and the skill `archteller` is installed, offer it with the architecture file. It refuses a file without a flow or a decision, so keep at least one flow.
- Otherwise draw a Mermaid diagram from the same nodes and relationships, as the specialist `arch-diagrams` describes. Use the same names as in the CALM file.
- Do not install anything for a picture.
