# AI and agents

**How should a model reach data and actions?** A fixed workflow or ordinary search is easier to verify when the steps are known.

Each pattern describes one variant of a small structure. A diagram cannot show that it works, so do the check too.

| ID | Use when | Cost or limitation | Verify beyond the diagram | Related controls | Reference |
| --- | --- | --- | --- | --- | --- |
| [PAT-024 Retrieval-augmented generation](retrieval-augmented-generation.pattern.json) | Answers must rest on approved content that the model was not trained on. | Retrieval quality limits answer quality; copied permissions can become stale. | Revoke access to a source and verify that its fragments no longer reach the user; ask a question with no supporting content and verify a refusal. | SEC-023, SEC-024, SEC-022 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide) |
| [PAT-025 Model gateway](model-gateway.pattern.json) | Several applications need consistent limits, routing and records for model calls. | The gateway is a shared failure point; a fallback model can behave differently. | Disable the primary model and verify that fallback traffic stays within approved endpoints and budgets. | SEC-017, SEC-029 | [Azure](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/azure-openai-gateway-guide) |
| [PAT-026 Mediated tool execution](mediated-tool-execution.pattern.json) | A model proposes actions that affect real systems. | Validation and confirmation add latency and policy upkeep. | Feed a tool result containing hostile instructions and verify that the gate denies the resulting call; time out a write and verify that it is not repeated. | SEC-007, SEC-009, SEC-019 | [OWASP](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) |
