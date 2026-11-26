# Week 17 · Day 1 (Monday) — Structured tracing

**Goal:** Record a trace with spans for every copilot request.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Create `trace.py` with a context manager:
   ```python
   import json, time, uuid, contextlib

   class Trace:
       def __init__(self, name):
           self.id, self.name, self.spans = uuid.uuid4().hex[:12], name, []
       @contextlib.contextmanager
       def span(self, name, **attrs):
           t0 = time.perf_counter(); rec = {"span": name, **attrs}
           try:
               yield rec
               rec["ok"] = True
           except Exception as e:
               rec.update(ok=False, error=repr(e)); raise
           finally:
               rec["ms"] = round((time.perf_counter() - t0) * 1000, 1); self.spans.append(rec)
       def save(self, path="traces.jsonl"):
           with open(path, "a") as f:
               f.write(json.dumps({"trace": self.id, "name": self.name, "spans": self.spans}) + "\n")
   ```

2. Wrap retrieval, every LLM call (record tokens) and every tool call in spans in your agent.

3. Run 5 questions. Write `trace_report.py` that prints p50/p95 latency per span type and total tokens.

## Check that it works

```bash
python trace_report.py
```

**Expected result:** A table such as `retrieve p50 40ms p95 70ms | llm p50 900ms ...` and total tokens for the 5 requests.

**Done when:** Every request has a trace and you can find the slowest step.

[← Back to week 17](../README.md)
