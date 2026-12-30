# How we run the chat agent

- The chat service talks to the browser, the agent to the model and to our tools. Conversations are kept in the session store.
- Every step of a conversation goes to the trace backend, with the whole text. Forty people can read it. We use it to find mistakes.
- The security log lies on a volume of the agent, so it is easy to find.
- Alarms: CPU above 80 %, and pods that start again.
- Once the agent answered in circles for a whole night. We deleted the namespace in the morning. The conversations were gone.
- Everything is scanned on Mondays, see `scan.csv`. Critical findings are to be fixed within 30 days.
- The list was taken on 28 December 2026.
