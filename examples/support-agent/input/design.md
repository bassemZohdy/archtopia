# The support agent

1. Ana signs in to the web app and gets a token. It is valid for eight hours and for all our services.
2. She writes her question. The web app sends the question and her token to the agent.
3. The agent gives the model the question, the list of tools, and the orders of the last year with all notes. Shops, drivers and customers write these notes.
4. The model says which tool to call. The agent calls it at the orders tool and sends Ana's token along.
5. The orders tool reads with Ana's token. The order service does not let customers change an address after payment. So for changes the tool uses the account `svc-support`, which may change every order.
6. The result goes back to the model, until it has an answer.

The audit log writes down the account, the tool and the time of each change.

We tested with twelve colleagues for two weeks. They liked it.
