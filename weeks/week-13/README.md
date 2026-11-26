# Week 13 — LLM fundamentals: models, prompts and structured output

**Phase:** Phase 3 — LLM and agent engineering (weeks 13–18)  
**Dates:** Mon 22 Feb 2027 to Sun 28 Feb 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Most new FDE jobs exist because companies want AI to work inside their business. You must know what
a large language model (LLM) can and cannot do, how to call it from code, how to control its output, and what it
costs. This week you run a model on your own computer, call it from Python, and turn free text into validated JSON —
the skill behind most customer AI integrations.

## Learning objectives

At the end of this week, you can:

- Explain tokens, context window, temperature and why LLMs make mistakes (hallucinations).
- Run a local model with Ollama and call it through an OpenAI-compatible API.
- Write system and user prompts with clear instructions, examples and output rules.
- Get structured JSON output and validate it with Pydantic.
- Measure latency, token use and cost, and compare two models.

## Study content

### What an LLM is

A **large language model** predicts the next **token** (a piece of a word) again and again. It learned patterns from a very large
amount of text. It does not look up facts in a database. So it can write fluent text that is **wrong**; this is called a
**hallucination**. Good systems give the model the right facts in the prompt (Phase 3 week 14: RAG) and check the output.

### Tokens, context window, temperature

Models read and write **tokens**. About 1 token ≈ ¾ of an English word. The **context window** is the maximum number of tokens
in one request (prompt + answer). Providers charge per input and output token. **Temperature** controls randomness:
0–0.3 for facts and extraction, higher for creative text. The same prompt can give different answers; design for that.

### Messages and prompts

Chat APIs take a list of **messages**. The **system** message sets the role and rules ("You are Brightline's support assistant.
Answer only from the provided policy."). **User** messages hold the request. **Assistant** messages hold earlier answers.
Good prompts are specific: the task, the context, the format, the limits, and 1–3 **examples** (few-shot).
Put instructions first, data second, and mark data clearly, for example inside `<document>` tags.

### Structured output

Programs need data, not prose. Ask for **JSON** with an exact schema and set JSON mode if the API supports it.
Then **validate** it with Pydantic. If validation fails, retry once with the error message, then fail safely.
Example use: turn a customer email into `{order_id, intent, priority}` so your code can route it.

### Choosing a model

Compare models on **quality** for your task, **latency**, **cost**, **context size** and **data rules** (where data is processed
and stored). Small local models (3B–8B parameters) are free and private but weaker. Hosted models are stronger but cost money
and send data to a provider. Read the provider's data-use terms before you send customer data. Use the smallest model that passes your tests.

## Diagrams

### How a chat request works

```mermaid
sequenceDiagram
  participant P as Your Python code
  participant O as Ollama (localhost:11434)
  participant M as Model (llama3.2:3b)
  P->>O: POST /v1/chat/completions {messages, temperature}
  O->>M: tokens in
  M-->>O: tokens out, one by one
  O-->>P: {choices[0].message.content, usage}
  P->>P: validate JSON with Pydantic
```

### Provider switch in llm.py

```mermaid
flowchart LR
  C["chat() / embed()"] --> S{"LLM_PROVIDER"}
  S -- ollama --> A["OpenAI SDK → localhost:11434/v1 (free)"]
  S -- gemini --> B["OpenAI SDK → Gemini OpenAI-compatible endpoint (free tier)"]
  S -- bedrock --> D["boto3 bedrock-runtime converse (paid)"]
```

## Resources (free, official docs first)

- [Ollama: Download and quickstart](https://ollama.com/download)
- [Ollama: OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- [OpenAI Python SDK (works with OpenAI-compatible servers)](https://github.com/openai/openai-python)
- [Anthropic: Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Google: Gemini API OpenAI compatibility](https://ai.google.dev/gemini-api/docs/openai)
- [Google: Gemini API pricing and free tier](https://ai.google.dev/gemini-api/docs/pricing)
- [Course LLM client (reference)](../../solutions/week-13-llm/llm.py)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Run a local model with Ollama | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Call the model from Python | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Prompt engineering for a support answer | [labs/day-3.md](labs/day-3.md) |
| Thursday | Structured extraction with validation | [labs/day-4.md](labs/day-4.md) |
| Friday | Compare models on cost and quality | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 13` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
