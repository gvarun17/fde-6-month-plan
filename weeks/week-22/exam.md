# Week 22 exam — Cloud AI on AWS II: AgentCore, agent memory and multi-cloud AI

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 22`

## Multiple-choice questions

### Q1. Which AgentCore part runs your agent code in isolated sessions?

- A) Memory
- B) Gateway
- C) Identity
- D) Runtime

### Q2. What does AgentCore Gateway do?

- A) Turns APIs/Lambdas into agent tools (MCP) and connects MCP servers
- B) Stores vectors
- C) Bills customers
- D) Trains models

### Q3. A hidden cost risk in AgentCore sample stacks is:

- A) S3 storage
- B) A NAT gateway billing every hour even when idle
- C) CloudWatch dashboards
- D) IAM roles

### Q4. Why can't AgentCore Runtime use the Ollama on your laptop?

- A) It can
- B) Cloud services cannot reach your local machine; use a hosted model
- C) Ollama has no API
- D) Ollama is illegal

### Q5. Long-term agent memory should be:

- A) Public
- B) Namespaced per user, masked, with retention and deletion
- C) Stored in the prompt forever
- D) Shared by all users

### Q6. What risk does delegated identity (acting with the user's rights) reduce?

- A) Latency
- B) Confused-deputy actions
- C) Token cost
- D) Cold starts

### Q7. Azure's closest equivalent to Bedrock Knowledge Bases retrieval is:

- A) Azure Files
- B) Azure DevOps
- C) Azure AI Search
- D) Azure Monitor

### Q8. Google's managed agent runtime on Vertex AI is called:

- A) Agent Engine (Agent Builder)
- B) BigQuery
- C) Firestore
- D) Cloud Run Jobs only

### Q9. AgentCore Runtime pricing is mainly based on:

- A) Lines of code
- B) Resources consumed (vCPU-hours, GB-hours) during sessions
- C) Number of IAM users
- D) A fixed monthly fee

### Q10. Before deploying in a customer's cloud, first ask about:

- A) Nothing
- B) Your favourite framework
- C) Accounts, regions, network rules, approved models and data residency
- D) Their logo colors

## Hands-on practical

### Agent platform runbook

Write `docs/agentcore-runbook.md` for Brightline's cloud team and prove each step: deploy, invoke, read logs/traces, rotate a tool credential, change the model version, roll back, delete a user's memory, and tear everything down. Include the monthly cost estimate.

**Steps:**

1. Run each procedure once and paste the command/output.
2. Mark every step that costs money.
3. Include the NAT-gateway warning.
4. End with a teardown checklist and its output.

**Check:**

```bash
grep -c '^## ' docs/agentcore-runbook.md
```

**Pass when:** At least 8 procedures, each with real output, plus a teardown that leaves no AgentCore resources.
