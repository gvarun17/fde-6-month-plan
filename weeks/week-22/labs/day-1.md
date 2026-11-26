# Week 22 · Day 1 (Monday) — Wrap the agent for AgentCore Runtime

**Goal:** Make your LangGraph agent runnable as an AgentCore entry point and test it locally.

> 💲 **Cost warning:** Free in this lab (local run only).

## Steps

1. `pip install bedrock-agentcore` (the AgentCore Python SDK). Check the current package name and quickstart in the Runtime getting-started guide.

2. Create `agent_app.py`:
   ```python
   from bedrock_agentcore.runtime import BedrockAgentCoreApp
   from copilot.graph import build_app   # your LangGraph supervisor

   app = BedrockAgentCoreApp()
   graph = build_app()

   @app.entrypoint
   def invoke(payload, context=None):
       q = payload.get("prompt", "")
       thread = payload.get("session_id", "default")
       out = graph.invoke({"question": q}, {"configurable": {"thread_id": thread}})
       return {"answer": out.get("answer"), "interrupt": str(out.get("__interrupt__", ""))}

   if __name__ == "__main__":
       app.run()
   ```

3. Switch the agent's LLM provider to Bedrock (AgentCore cannot reach your laptop's Ollama).

4. Run locally: `python agent_app.py` and call it: `curl -s -X POST localhost:8080/invocations -H 'Content-Type: application/json' -d '{"prompt": "Where is order 42?"}'` (port and path from the SDK docs).

## Check that it works

```bash
curl -s -X POST localhost:8080/invocations -H 'Content-Type: application/json' -d '{"prompt":"Where is order 42?"}'
```

**Expected result:** JSON with an answer that says order 42 was Delivered.

**Done when:** The agent runs locally behind the AgentCore entry point.

[← Back to week 22](../README.md)
