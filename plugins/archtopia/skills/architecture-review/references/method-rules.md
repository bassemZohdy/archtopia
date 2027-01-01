# Method rules

These rules ask how a design is described, compared and reviewed. The controls of the catalog ask about the system itself. The numbers have gaps, because the other rules of the old list live on as controls. They are own rules of this library: where one names a standard, the standard is the user's choice, and the rule only asks to say which edition it is.

Go through the table for every review. If the condition is not met, the answer is `does not apply`, and one line for all such rules is enough. A rule marked "each" fails when one case fails.

## Descriptions

| Rule | Applies when | Statement | What shows it |
| --- | --- | --- | --- |
| RULE-018 Views agree | There are two or more views or documents of the same system | Each view agrees with the views beside it, and with the requirements, constraints and decisions that it refers to | Your own comparison. A contradiction is a `fail`, also when somebody owns it. A part that is left out on purpose is none, if the view says so |
| RULE-003 Concerns have a view | The description follows a structure of viewpoints and views | Each recorded concern of a stakeholder is answered by at least one view | The list of concerns, and the view for each |
| RULE-004 Edition of the description standard | The organization uses a standard for architecture descriptions, such as ISO/IEC/IEEE 42010 | The description says which edition it follows | A sentence in the description |
| RULE-020 Level of C4 diagrams | There is a C4 diagram | Each C4 diagram names its level in the title. It breaks one element down into parts of that level, and shows people and neighbours only as context | The title and the elements. A context diagram breaks nothing down: it shows the system as a whole, with its people and neighbours |

## Contracts and names

| Rule | Applies when | Statement | What shows it |
| --- | --- | --- | --- |
| RULE-008 Edition of OpenAPI | An HTTP API is described with OpenAPI | Each contract states the edition of the OpenAPI Specification, apart from the version of the API | Two separate fields in the contract |
| RULE-009 Edition of AsyncAPI | The system sends or receives messages, and other teams or organizations depend on them | Each channel and its messages are described in a stated edition of AsyncAPI | The document, and a list of channels that fits the running broker |
| RULE-014 Names in telemetry | A part sends OpenTelemetry data | Attribute names follow a stated and fixed version of the OpenTelemetry semantic conventions | The version, and a sample or the settings |

RULE-009 without any AsyncAPI document is a `fail` when the condition is met: the statement asks for this description.

## Baselines and ratings

| Rule | Applies when | Statement | What shows it |
| --- | --- | --- | --- |
| RULE-002 Quality model | A model of product quality is used to order the questions, such as ISO/IEC 25010 | The model and its edition are written down | A sentence in the review or the description |
| RULE-005 Security baseline | Security requirements are checked against a published standard | The standard and its edition are written down | The name and edition, and identifiers from that edition |
| RULE-041 Ratings of security risks | Security risks are rated by likelihood and effect, in the material or in your own findings | The scale is written down, and each scenario is rated on its own. No number is shown as an objective truth, and the decision about the risk stands apart from its rating | The scale, a rating for each scenario, and the decision |

## Comparisons and costs

| Rule | Applies when | Statement | What shows it |
| --- | --- | --- | --- |
| RULE-032 Eligible before scored | Products are compared with weighted criteria | Mandatory requirements about license, location of data, security and use in production are checked before anything is scored. Only eligible editions are scored, in the way they will be run and supported | A check of each product and edition, before the scores |
| RULE-033 No bonus for what is already there | Products are compared for a new system without a predecessor | Existing contracts and what the team already knows earn no points, unless the comparison says that they count | The stated scope, and scores that fit it |
| RULE-036 Revision of the FinOps Framework | The organization applies the FinOps Framework to this system | The revision is written down | A sentence with the revision |
| RULE-037 Bills of several providers | Costs from more than one provider or bill are compared | The data is brought to a stated version of FOCUS, and each export was checked against it before the comparison | The version, and the result of the check for each export |

## The review itself

These three are for you. Follow them, and check them again in the findings before you hand over. When the reviewed material contains an earlier review, they apply to that one too.

| Rule | Statement |
| --- | --- |
| RULE-019 Conflicts between topics | Contradictions between concerns are looked for and settled, or handed to somebody who can: retries and time limits, caching and separation, keeping and deleting |
| RULE-040 Complete findings | Each finding about a risk states the effect, how likely or how sure it is, what to do, who owns or decides it, and how to see that it is solved |
| RULE-042 Assumptions and gaps | Each assumption and each gap names its place, and what follows if it stays open |
