# Week 18 — Agent orchestration with LangGraph: state, checkpoints and multi-agent systems

**Phase:** Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)  
**Dates:** Mon 29 Mar 2027 to Sun 04 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Your week 10 agent was a simple loop. Real customer agents run long, multi-step processes: they classify a
request, call several specialists, wait for a human approval (sometimes for hours), and must resume after a crash.
LangGraph models an agent as a state machine with persistent checkpoints, and many FDE teams use it in production.
This week you rebuild the Brightline copilot as a LangGraph multi-agent system with human approval.

## Learning objectives

At the end of this week, you can:

- Model an agent as a graph: state, nodes, edges and conditional routing.
- Persist state with a checkpointer and resume a conversation by thread ID.
- Pause for human approval with `interrupt` and resume with `Command(resume=...)`.
- Connect an LLM with tools inside a graph (ToolNode pattern).
- Build a supervisor that routes work to specialist agents, and compare it with your week 10 agent on the eval set.

## Study content

### Why a graph

A plain agent loop hides its control flow inside the model. A **graph** makes it explicit: **nodes** are steps (functions),
**edges** say what runs next, and **conditional edges** choose the next node from the state. You can test each node,
draw the graph, and limit what the model can do. Use the model for decisions only where you need it.

### State and reducers

The **state** is a typed dict that flows through the graph, for example `question`, `intent`, `messages`, `answer`.
Each node returns a partial update. A **reducer** says how to merge updates; `add_messages` appends chat messages
instead of replacing them. Keep the state small and serializable (strings, numbers, lists, dicts).

### Checkpoints and threads

A **checkpointer** saves the state after every step. `InMemorySaver` is for tests; `SqliteSaver` or a Postgres saver is for
real use. Each conversation has a **thread ID** in `config={"configurable": {"thread_id": "..."}}`. With checkpoints you can
resume after a crash, continue a conversation later, and inspect or replay earlier steps ("time travel").

### Human in the loop with interrupts

Inside a node, `interrupt(payload)` pauses the graph and returns the payload to your app (for example "approve ticket for
order 42?"). The state is saved. Later, `graph.invoke(Command(resume="approve"), config)` continues from the same point.
An interrupt needs a checkpointer. This is the production version of the approval flow you built in week 10.

### Multi-agent patterns

**Supervisor:** one router decides which specialist agent handles the next step. **Specialists:** small agents with few tools
and a narrow prompt (policy agent, order agent, ticket agent). **Hand-offs** pass control and context between agents.
More agents add cost, latency and failure points. Use multiple agents only when one agent with good tools fails your evals.

## Diagrams

### Brightline supervisor graph

```mermaid
flowchart TD
  S(["START"]) --> C["classify (rules or small LLM)"]
  C -->|policy| P["policy_agent: search_policy"]
  C -->|order| O["order_agent: get_order, customer_orders"]
  C -->|ticket| T["ticket_agent: prepare ticket"]
  T --> H{"interrupt: human approves?"}
  H -->|approve| K["create_ticket via API"]
  H -->|reject| N["explain, no action"]
  P --> E(["END"])
  O --> E
  K --> E
  N --> E
```

### Checkpoint and resume

```mermaid
sequenceDiagram
  participant U as Support agent (UI)
  participant G as LangGraph app
  participant DB as SqliteSaver
  U->>G: invoke(question, thread_id=t3)
  G->>DB: save state after each node
  G-->>U: __interrupt__ {action: create_ticket, order_id: 42}
  Note over U: hours later
  U->>G: invoke(Command(resume="approve"), thread_id=t3)
  G->>DB: load state of t3
  G-->>U: "Ticket 1001 created"
```

## Resources (free, official docs first)

- [LangGraph overview (official docs)](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangGraph: Interrupts (human in the loop)](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [LangGraph: Persistence and checkpointers](https://docs.langchain.com/oss/python/langgraph/persistence)
- [LangGraph: Multi-agent systems](https://docs.langchain.com/oss/python/langchain/multi-agent)
- [langchain-ollama (ChatOllama)](https://docs.langchain.com/oss/python/integrations/chat/ollama)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Tested reference: routing + checkpoint + interrupt](../../solutions/week-18-langgraph/graph_hitl.py)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Your first StateGraph (no LLM) | [labs/day-1.md](labs/day-1.md) |
| Tuesday | LLM node with tools inside a graph | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Checkpoints and human approval | [labs/day-3.md](labs/day-3.md) |
| Thursday | Supervisor with specialist agents | [labs/day-4.md](labs/day-4.md) |
| Friday | Compare the single agent and the multi-agent graph | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 18` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
