# Week 20 · Day 3 (Wednesday) — Wrap a SaaS API as an MCP server

**Goal:** Turn GitHub's REST API into a safe, read-only MCP server.

> 💲 **Cost warning:** Free. Create a GitHub fine-grained personal access token with **read-only** access to one test repository. Never use a token with write or admin rights here.

## Steps

1. Create a test repo `brightline-issues` and add 3 issues by hand (for example "Same Day policy gap", "Add PDF support", "Rotate API key").

2. Create `github_mcp.py` with `MCPServer("github-readonly")` and two tools: `list_issues(state: str = "open")` and `get_issue(number: int)`, using `requests` with the token from `GITHUB_TOKEN` and a 10-second timeout.

3. Return only the fields the agent needs (number, title, state, labels, first 500 characters of the body). Do not return the token or full API responses.

4. Run it with the stdio transport and test it in the MCP Inspector (`mcp dev github_mcp.py`).

## Check that it works

```bash
mcp dev github_mcp.py   # call list_issues in the Inspector
```

**Expected result:** The Inspector shows 2 tools; `list_issues` returns your 3 issues with trimmed fields.

## Clean-up

- Delete the GitHub token when you finish the course (Settings → Developer settings → Fine-grained tokens).

**Done when:** The agent can read issues with a read-only token, and responses are trimmed.

[← Back to week 20](../README.md)
