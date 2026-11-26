# Week 13 · Day 1 (Monday) — Run a local model with Ollama

**Goal:** Install Ollama, download a small model and chat with it.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Install Ollama from https://ollama.com/download (Windows, macOS or Linux). In WSL you can use the Linux install script, or the Windows app and call it from WSL.

2. Download two models: `ollama pull llama3.2:3b` (about 2 GB) and `ollama pull nomic-embed-text` (embeddings, for next week). You need about 8 GB of RAM.

3. Chat in the terminal: `ollama run llama3.2:3b`. Ask: "Explain an API in one sentence." Type `/bye` to exit.

4. Ask it a Brightline question it cannot know: "What is Brightline's return window for chairs?" Note the made-up answer. This is a hallucination.

5. List models: `ollama list`. Check the server: `curl -s localhost:11434/api/tags`.

## Check that it works

```bash
curl -s localhost:11434/api/tags | python3 -c "import sys,json; print(sorted(m['name'] for m in json.load(sys.stdin)['models']))"
```

**Expected result:** A list that includes `llama3.2:3b` and `nomic-embed-text:latest`.

**Done when:** Both models are installed and you saw one hallucination.

[← Back to week 13](../README.md)
