# Capstones

| # | Project | Phase / week | Brief |
|---|---|---|---|
| 1 | Account Health Report CLI | Phase 1 · week 6 | [capstone-1](capstone-1/README.md) |
| 2 | Brightline Integration Service | Phase 2 · week 12 | [capstone-2](capstone-2/README.md) |
| 3 | Brightline Support Copilot | Phase 3 · week 18 | [capstone-3](capstone-3/README.md) |
| 4 | Support Copilot on AWS | Phase 4 · week 23 | [capstone-4](capstone-4/README.md) |

All four use the same fictional customer, **Brightline Office Supply** (`data/` and `data/kb/`), so each one builds on the one before it, like a real FDE engagement.

```mermaid
flowchart LR
  C1["1 · CLI + API client"] --> C2["2 · Integration service (data + API)"] --> C3["3 · AI copilot (RAG + agents)"] --> C4["4 · Production on AWS"]
```
