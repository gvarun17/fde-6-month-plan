# Capstones

| # | Project | Phase / week | Brief |
|---|---|---|---|
| 1 | Account Health Report CLI | Phase 1 · week 3 | [capstone-1](capstone-1/README.md) |
| 2 | Brightline Integration Service | Phase 1 · week 6 | [capstone-2](capstone-2/README.md) |
| 3 | Brightline Support Copilot | Phase 2 · week 12 | [capstone-3](capstone-3/README.md) |
| 4 | Support Copilot on AWS | Phase 3 · week 17 | [capstone-4](capstone-4/README.md) |
| 5 | Multi-agent Operations Copilot on AWS | Phase 4 · week 23 | [capstone-5](capstone-5/README.md) |

All five use the same fictional customer, **Brightline Office Supply** (`data/` and `data/kb/`), so each one builds on the one before it, like a real FDE engagement.

```mermaid
flowchart LR
  C1["1 · CLI + API client"] --> C2["2 · Integration service"] --> C3["3 · AI copilot (RAG + agent)"] --> C4["4 · Copilot on AWS (Lambda)"] --> C5["5 · Multi-agent copilot on AgentCore"]
```
