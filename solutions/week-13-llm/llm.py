"""One small LLM client for the whole course.

Choose the provider with the LLM_PROVIDER environment variable:
  ollama  (default, free, local)  - needs `ollama serve` and a pulled model
  gemini  (free tier with limits) - needs GEMINI_API_KEY
  bedrock (paid, AWS)             - needs AWS credentials and model access

Model names change over time. Check the provider's model list and set
LLM_MODEL / EMBED_MODEL if the defaults below stop working.
"""
import json
import os
import time

PROVIDER = os.environ.get("LLM_PROVIDER", "ollama")

DEFAULTS = {
    "ollama": {"base_url": "http://localhost:11434/v1", "model": "llama3.2:3b", "embed": "nomic-embed-text"},
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
               "model": "gemini-2.5-flash", "embed": "gemini-embedding-001"},
    "bedrock": {"model": "amazon.nova-micro-v1:0", "embed": "amazon.titan-embed-text-v2:0"},
}
CFG = DEFAULTS[PROVIDER]
MODEL = os.environ.get("LLM_MODEL", CFG["model"])
EMBED_MODEL = os.environ.get("EMBED_MODEL", CFG["embed"])


def _openai_client():
    from openai import OpenAI
    key = os.environ.get("GEMINI_API_KEY") if PROVIDER == "gemini" else "ollama"
    return OpenAI(base_url=CFG["base_url"], api_key=key)


def chat(messages, temperature=0.2, tools=None, json_mode=False):
    """Send chat messages. Return dict: text, tool_calls, usage, latency_s."""
    t0 = time.time()
    if PROVIDER in ("ollama", "gemini"):
        kw = {"model": MODEL, "messages": messages, "temperature": temperature}
        if tools:
            kw["tools"] = tools
        if json_mode:
            kw["response_format"] = {"type": "json_object"}
        r = _openai_client().chat.completions.create(**kw)
        m = r.choices[0].message
        calls = [{"id": c.id, "name": c.function.name, "arguments": json.loads(c.function.arguments or "{}")}
                 for c in (m.tool_calls or [])]
        usage = {"input": getattr(r.usage, "prompt_tokens", 0), "output": getattr(r.usage, "completion_tokens", 0)}
        return {"text": m.content or "", "tool_calls": calls, "usage": usage, "latency_s": round(time.time() - t0, 2)}
    if PROVIDER == "bedrock":
        import boto3
        brt = boto3.client("bedrock-runtime", region_name=os.environ.get("AWS_REGION", "us-east-1"))
        system = [{"text": m["content"]} for m in messages if m["role"] == "system"]
        conv = [{"role": m["role"], "content": [{"text": m["content"]}]} for m in messages if m["role"] in ("user", "assistant")]
        r = brt.converse(modelId=MODEL, messages=conv, system=system,
                         inferenceConfig={"temperature": temperature, "maxTokens": 800})
        text = "".join(c.get("text", "") for c in r["output"]["message"]["content"])
        u = r.get("usage", {})
        return {"text": text, "tool_calls": [], "usage": {"input": u.get("inputTokens", 0), "output": u.get("outputTokens", 0)},
                "latency_s": round(time.time() - t0, 2)}
    raise ValueError(f"unknown LLM_PROVIDER: {PROVIDER}")


def embed(texts):
    """Return one vector (list of floats) per input text."""
    if PROVIDER in ("ollama", "gemini"):
        r = _openai_client().embeddings.create(model=EMBED_MODEL, input=texts)
        return [d.embedding for d in r.data]
    if PROVIDER == "bedrock":
        import boto3
        brt = boto3.client("bedrock-runtime", region_name=os.environ.get("AWS_REGION", "us-east-1"))
        out = []
        for t in texts:
            r = brt.invoke_model(modelId=EMBED_MODEL, body=json.dumps({"inputText": t}))
            out.append(json.loads(r["body"].read())["embedding"])
        return out
    raise ValueError(f"unknown LLM_PROVIDER: {PROVIDER}")


if __name__ == "__main__":
    out = chat([{"role": "system", "content": "Answer in one short sentence."},
                {"role": "user", "content": "What is a Forward Deployed Engineer?"}])
    print(out["text"])
    print({k: out[k] for k in ("usage", "latency_s")})
