# Week 22 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: D

**Which AgentCore part runs your agent code in isolated sessions?** → Runtime

Runtime is the managed compute for agents.

### Q2 — Answer: A

**What does AgentCore Gateway do?** → Turns APIs/Lambdas into agent tools (MCP) and connects MCP servers

It is a governed tool entry point.

### Q3 — Answer: B

**A hidden cost risk in AgentCore sample stacks is:** → A NAT gateway billing every hour even when idle

Avoid VPC/NAT setups for small labs.

### Q4 — Answer: B

**Why can't AgentCore Runtime use the Ollama on your laptop?** → Cloud services cannot reach your local machine; use a hosted model

Use Bedrock (or another reachable endpoint).

### Q5 — Answer: B

**Long-term agent memory should be:** → Namespaced per user, masked, with retention and deletion

Memory is personal data.

### Q6 — Answer: B

**What risk does delegated identity (acting with the user's rights) reduce?** → Confused-deputy actions

The agent cannot do more than the user may do.

### Q7 — Answer: C

**Azure's closest equivalent to Bedrock Knowledge Bases retrieval is:** → Azure AI Search

AI Search provides indexing and vector/hybrid retrieval.

### Q8 — Answer: A

**Google's managed agent runtime on Vertex AI is called:** → Agent Engine (Agent Builder)

Vertex AI Agent Engine runs agents.

### Q9 — Answer: B

**AgentCore Runtime pricing is mainly based on:** → Resources consumed (vCPU-hours, GB-hours) during sessions

Consumption-based, with no minimum fee.

### Q10 — Answer: C

**Before deploying in a customer's cloud, first ask about:** → Accounts, regions, network rules, approved models and data residency

Constraints decide the design.

## Practical — how to grade it

Pass when each procedure has evidence, costs are marked, and teardown output shows the runtime, gateway, memory and related ECR/log resources deleted.
