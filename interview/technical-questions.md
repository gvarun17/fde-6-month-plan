# Top 50 technical interview questions for FDE roles (with model answers)

Practise out loud. Each answer should take about 2 minutes. Cover the answer, speak, then compare. Add your own project example to each answer. That is what interviewers remember.

## Python and engineering (1–8)

**1. List vs tuple vs set vs dict — when do you use each?**
A list is ordered and mutable: use it for sequences you change. A tuple is ordered and immutable: use it for fixed records and dict keys. A set holds unique items with O(1) average membership tests: use it to remove duplicates and test "seen". A dict maps keys to values with O(1) average lookup: use it to count, group and index. Example: in Capstone 1, I joined items to products with a dict `{product_id: price}`, so the join is O(n) instead of O(n·m).

**2. How do you handle errors in Python code that processes customer data?**
I catch specific exceptions (`ValueError`, `KeyError`), not a bare `except`. Bad rows are counted, logged with their ID and reason, and reported; they do not crash the run, and I never fix them silently. Critical problems (a missing column, a duplicate primary key) stop the run with a clear error and a non-zero exit code.

**3. What is a virtual environment, and why use one?**
A venv is an isolated set of packages for one project. It prevents version conflicts between projects and makes the setup reproducible with `requirements.txt` (or a lock file). In containers the image plays the same role, but I still pin versions.

**4. How do you structure a Python project you hand over to a customer?**
I use a package folder (`app/` or `brightline/`), `tests/` (unit and integration), `pyproject.toml` or `requirements.txt`, a Dockerfile, a Makefile with one command per task, settings from environment variables, a README with a quickstart, and `docs/` with a runbook and architecture. Lint and tests run in CI.

**5. What makes a good unit test?**
It is fast, isolated (no network, no real data), deterministic and focused on one behavior. Its name says what it checks. It covers edge cases and the error path. I add a regression test for every bug I fix. I mock external APIs at the boundary, and I keep a few integration tests for the real connections.

**6. Explain `async`/`await` in one minute. When does it help?**
`async` functions can pause at `await` while waiting for I/O, so one thread can serve many requests at the same time. It helps for I/O-bound work: HTTP calls, database calls, LLM calls. It does not speed up CPU-bound work. In FastAPI, async endpoints must not call blocking libraries; if they must, use a sync endpoint or a thread pool.

**7. What are type hints and Pydantic for?**
Type hints document expected types and let tools (mypy, IDEs) find bugs early. Pydantic uses type hints to **validate and parse data at run time**: request bodies, settings, and LLM JSON output. In my copilot, Pydantic rejected invalid tool arguments from the model before they reached the database.

**8. How do you debug a problem in code you have never seen?**
Reproduce it; read the full error and the logs; find the entry point and follow the request path (search for the error text or the route); form one hypothesis and test it with the smallest change or a breakpoint; fix it; add a test; write down what I learned for the next person.

## HTTP, APIs and integration (9–15)

**9. What happens when you call `GET https://api.example.com/orders/42`?**
DNS resolves the host to an IP; a TCP connection and a TLS handshake are made; the client sends the request line, headers and no body; the server routes it, checks auth, reads data and returns a status code, headers and a JSON body. The client checks the status and parses the body.

**10. 401 vs 403 vs 404 vs 422 vs 429?**
401: not authenticated (missing or bad credentials). 403: authenticated but not allowed. 404: resource not found (sometimes also used to hide resources). 422: the request is well-formed but fails validation. 429: too many requests; respect `Retry-After`.

**11. How do you build a reliable API client?**
Timeouts on every call; retries only for temporary errors (429, 502, 503, 504, connection errors) with exponential backoff and jitter; respect rate-limit headers; handle pagination; make write calls idempotent (idempotency keys); log request IDs; and mock the API in unit tests.

**12. What is idempotency, and why does it matter for integrations?**
An operation is idempotent if doing it twice has the same effect as doing it once. Networks fail and systems retry, so non-idempotent writes create duplicates (double tickets, double charges). Use upserts by key in pipelines, and idempotency keys for POST requests.

**13. How do you secure a webhook endpoint?**
Verify an HMAC signature of the raw body with a shared secret, using a constant-time comparison. Optionally check a timestamp to block replays. Use HTTPS. Return 2xx quickly and process asynchronously. Make processing idempotent, because senders retry.

**14. REST vs webhooks vs polling vs message queues?**
REST: the client asks when it needs data. Polling: the client asks repeatedly, which is simple but wasteful and slow to notice changes. Webhooks: the source pushes events to you, which is near real time but needs a public, secured endpoint. Queues (SQS, Kafka): decouple producers and consumers, buffer spikes and allow retries; use them when volume or reliability needs grow.

**15. How do you handle pagination and large exports from a customer API?**
Follow the API's method (cursor, page numbers or a `Link` header). Prefer cursors for stable results. Save a checkpoint after each page so a failure can resume. Respect rate limits. For very large data, ask for a bulk export (files in S3) instead of millions of API calls.

## SQL and data (16–22)

**16. INNER JOIN vs LEFT JOIN? How do you find customers with no orders?**
INNER keeps only matching rows; LEFT keeps all left rows and fills NULLs. Anti-join: `customers LEFT JOIN orders ... WHERE orders.order_id IS NULL`. In the Brightline data this finds 3 customers.

**17. WHERE vs HAVING?**
WHERE filters rows before grouping; HAVING filters groups after aggregation, for example `HAVING COUNT(*) >= 10`.

**18. What are window functions? Give an example.**
They compute over related rows but keep every row: `RANK() OVER (PARTITION BY category ORDER BY revenue DESC)` for the top product per category, `LAG(n) OVER (ORDER BY month)` for month-over-month change, and `SUM(x) OVER (ORDER BY month)` for running totals.

**19. What is an index? When does it hurt?**
A sorted structure that speeds lookups and joins on its columns. It costs storage and slows writes. Too many indexes on a write-heavy table hurt. Check with `EXPLAIN` (SEARCH vs SCAN).

**20. How do you prevent SQL injection?**
Always use parameterized queries (`?` or `%s`) and never string formatting. Use least-privilege database users and read-only connections where possible. In an LLM SQL tool, also allow only SELECT, add LIMIT, set timeouts and use a read-only connection.

**21. ETL vs ELT? Full vs incremental loads?**
ETL transforms before loading; ELT loads raw data and transforms inside the warehouse. A full load reloads everything (simple, slow); an incremental load uses a watermark or change data capture to load only new or changed rows (fast, more complex). Both must be idempotent.

**22. What data-quality checks do you run on a new customer data set?**
Schema/columns present; key uniqueness and not-null; allowed values; ranges and logical dates; referential integrity; row counts vs expectations; duplicates; and **business rules from the customer's own documents**. In Brightline, 171 of 248 Same Day orders broke the shipping policy, and I reported it instead of "fixing" it.

## Containers, cloud and delivery (23–30)

**23. Image vs container? Why containers for FDE work?**
An image is a packaged, read-only file system with the app and its dependencies; a container is a running instance. Containers make the app run the same in my laptop, CI and the customer's environment, which removes "works on my machine" problems.

**24. How do you make a Docker image smaller and safer?**
Use a slim base image; install dependencies before copying code (layer cache); use `--no-cache-dir`; add a `.dockerignore`; use multi-stage builds when compiling; run as a non-root user; never bake secrets in; scan images; pin versions.

**25. Explain IAM users, roles and policies.**
Users are identities with long-term credentials; roles are assumed and give temporary credentials (for services, CI or federated users); policies are JSON documents that allow or deny actions on resources, with default deny. Least privilege: only what the task needs. My Lambda role could read one S3 prefix, one SSM path, write two DynamoDB tables and invoke one model.

**26. How does GitHub Actions deploy to AWS without keys?**
OIDC: GitHub issues a signed token per workflow run; AWS trusts GitHub's OIDC provider; a role's trust policy allows only a specific repo/branch (`sub` claim) and audience; the workflow gets short-lived credentials. Nothing long-lived is stored.

**27. Lambda vs ECS Fargate vs EC2?**
Lambda: event-driven, pay per request, no servers, 15-minute limit and cold starts; best for spiky or low traffic. Fargate: containers that run continuously without managing servers; good for steady traffic, long connections and streaming. EC2: full control and full responsibility; for special needs (GPUs, custom OS). Choose by traffic pattern, latency, cost and team skills.

**28. What is Terraform state, and why does it matter?**
State maps your code to real resources so Terraform knows what to create, change or destroy. It can contain secrets. In teams, keep it in a remote backend (S3) with locking; never edit it by hand or commit it.

**29. How do you manage secrets in a deployment?**
Never in code, images, Git or logs. Locally use `.env` (git-ignored) with a committed `.env.example`. In CI use encrypted secrets or OIDC. In AWS use SSM Parameter Store SecureString or Secrets Manager, read at runtime through the IAM role. Rotate secrets, and rotate them immediately after a leak.

**30. What do you monitor for a customer deployment?**
User-facing symptoms: error rate, latency percentiles (p95), availability. For AI apps also: tokens and cost per request, handover rate, eval scores over time, and user feedback. Alerts go to on-call, and every alert has a runbook. Logs are structured and masked.

## LLMs, RAG and agents (31–42)

**31. What is a token, and why do you care?**
A token is a piece of text that the model reads or writes (about ¾ of an English word). Tokens set cost (priced per input/output token), latency, and the context-window limit. I track tokens per request in traces and design prompts to stay small.

**32. Why do LLMs hallucinate, and how do you reduce it?**
They predict likely text, not verified facts. Reduce it by grounding: RAG with relevant context, instructions to answer only from context and cite sources, refusing when retrieval is weak (a code-level threshold), low temperature, structured outputs, and evals that measure faithfulness.

**33. Explain RAG end to end.**
Indexing: load documents → chunk with metadata → embed → store in a vector index. Query: embed the question → retrieve top-k (often hybrid BM25 + vectors) → optionally rerank → build a prompt with the rules and chunks → generate → return the answer with citations. Measure retrieval and generation separately.

**34. How do you choose chunk size and k?**
Experimentally, with a golden set: try a few chunk sizes along natural boundaries, measure hit rate@k and MRR, then answer accuracy, latency and tokens. Pick the smallest setup that meets the target. Change one variable at a time.

**35. RAG vs fine-tuning?**
RAG adds knowledge at query time; you update documents without retraining, and you get citations. Fine-tuning changes the model's behavior and style or teaches a narrow format; it is costly to update and does not give citations. For policies that change, use RAG. Fine-tune only when prompting plus RAG cannot reach the required behavior.

**36. How do you evaluate an LLM application?**
A fixed golden set built with the customer; retrieval metrics (hit rate, MRR); answer checks (exact rules, plus an LLM-as-judge for correctness and faithfulness with human spot checks); agent cases (right tools, steps within the limit); attack cases; plus latency and cost. Run it in CI as a gate and track it over time.

**37. What is tool calling? Who executes the tool?**
The model returns a structured request to call a named function with JSON arguments. **My code** validates the arguments, executes the function with least privilege, and returns the result. The model never executes anything itself.

**38. When do you use an agent vs a fixed workflow?**
Use a workflow when the steps are known and stable (cheaper, predictable, easier to test). Use an agent when the steps depend on the input and need flexible tool choice. Even then, limit steps, tools and permissions, and require approval for actions.

**39. What is prompt injection, and how do you defend against it?**
Instructions hidden in input (direct) or in content the system reads (indirect) that try to override the rules. There is no perfect fix, so use layers: label untrusted content as data, least-privilege and read-only tools, authorization in code (not in the model), human approval for actions, output filters (PII, links), and attack cases in the eval suite.

**40. What is MCP?**
The Model Context Protocol is an open client–server protocol that lets AI applications use tools, resources and prompts from servers in a standard way. I wrote one MCP server for the Brightline tools, and any MCP client (a desktop assistant, an IDE, my agent) can use it without new integration code.

**41. How do you reduce LLM cost and latency?**
Use a smaller model if it passes the evals; send shorter prompts and fewer chunks; cache answers and embeddings; limit output tokens; stream responses for perceived speed; batch offline work; route simple requests to cheap models. Measure with traces before and after.

**42. How do you handle customer data with hosted LLMs?**
Know the data classification and the customer's rules; read the provider's data-use and retention terms (free tiers may differ); prefer models inside the customer's cloud (for example Bedrock in their account) or local models for sensitive data; mask PII; log only what is needed with retention limits; document the data flow for the security review.

## Security, reliability and FDE judgment (43–50)

**43. OAuth 2.0 vs OIDC vs SSO? How does your API trust a JWT?**
OAuth 2.0 delegates access (access tokens); OIDC adds identity (ID tokens) for login; SSO lets users log in once with the company identity provider. To trust a JWT, verify the signature (JWKS/public key), the issuer, the audience and the expiry, and then use claims such as `sub` for authorization in code.

**44. What is a circuit breaker?**
After repeated failures to a dependency, stop calling it for a cool-down period and return a fallback, then test it again with a few requests. It prevents cascading failures and keeps the user experience predictable.

**45. What is an SLO? Give one for the copilot.**
A measurable reliability target. Example: "95% of chat requests start streaming within 2 seconds, measured monthly", and "answer accuracy on the golden set ≥ 0.8 on every release".

**46. Walk me through how you respond to a production incident.**
Acknowledge it; assess impact and severity; communicate; mitigate first (roll back, disable a feature, fall back); then find the root cause and fix it; verify; and write a blameless postmortem with owned action items, including better detection.

**47. A customer says "the AI is wrong". What do you do?**
Get concrete examples (inputs, outputs, time). Reproduce them with traces. Classify the failure: retrieval, generation, tool or data, or a wrong expectation. Add the cases to the golden set, fix the cause, run the evals and report back with before/after numbers.

**48. How do you scope a vague request like "we need AI for support"?**
Discovery first: the current process, volume, top request types, pain and cost, data and access, constraints, success metrics and decision makers. Then propose an MVP with clear non-goals and testable acceptance criteria, a 2-week pilot, metrics and risks, and get written agreement.

**49. How do you balance customer requests with the product roadmap?**
Solve the customer's problem with configuration or integration when possible. Avoid one-off forks that nobody can maintain. When several customers need the same thing, give the product team structured feedback with evidence. Be clear about what you can and cannot promise.

**50. Tell me about a trade-off you made in your projects.**
Example: in Capstone 4 I chose Lambda with an in-memory index loaded from S3 instead of a managed vector database. Pros: near-zero idle cost, fewer services, fast cold start for about 20 chunks. Cons: it does not scale to large corpora, and streaming is harder. I documented when to switch (corpus > ~50k chunks or steady traffic) and the alternative (pgvector or OpenSearch, Fargate).
