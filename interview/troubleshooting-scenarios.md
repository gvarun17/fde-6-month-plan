# 10 troubleshooting scenarios (with reference answers)

Method for every scenario: **clarify impact and timeline → what changed? → check signals (logs, traces, metrics, evals) → isolate the layer → test one hypothesis → mitigate → fix → prevent.**

Give yourself 5 minutes per scenario. Write: first 3 checks, likely causes, fix, prevention. Then compare.

---

### 1. "The copilot's answers got much worse since Monday."
**First checks:** deploy history (code, prompt, model, config) since Monday; eval-suite results per release; traces for retrieval scores.
**Likely causes:** the embedding model changed but the index was not rebuilt (vectors no longer comparable); a prompt change; the provider changed or retired the default model; new documents broke chunking.
**Fix:** roll back, or rebuild the index with the current embedding model; pin model versions.
**Prevent:** store the embedding-model name in the index and refuse to start on a mismatch; run the eval gate on every change to prompt, model or index.

### 2. The nightly pipeline "succeeded" but the dashboard shows half the usual orders.
**First checks:** row counts per step in the run log; the source file size and date; quality-report row counts; the watermark value.
**Likely causes:** a partial export from the customer; the watermark moved forward after a failed load; a filter or timezone bug; duplicate removal on the wrong key.
**Fix:** reset the watermark, re-run the idempotent load, confirm the counts with the customer.
**Prevent:** add a row-count range check (fail if more than 30% below the 7-day average); move the watermark only after a successful commit.

### 3. The API returns 502 in production but works locally.
**First checks:** gateway/load-balancer logs vs app logs; container or Lambda logs at the same timestamps; health checks.
**Likely causes:** the app crashes at start-up (missing env var or secret), a timeout between the gateway and the app (the LLM call is slower than the gateway timeout), the wrong port or host binding (`127.0.0.1` instead of `0.0.0.0`), memory limits.
**Fix:** read the start-up error and fix the config; raise the timeout or stream responses; bind to `0.0.0.0`.
**Prevent:** fail-fast settings validation; a smoke test after deploy; alarms on 5xx.

### 4. Webhooks from the customer system are all rejected with 401.
**First checks:** when it started; whether the secret was rotated; whether the signature is computed over the **raw** body; header names and encoding (hex vs base64).
**Likely causes:** a secret mismatch after rotation; a middleware that parses and re-serializes JSON before verification; whitespace changes in the body; a different hash algorithm.
**Fix:** verify on the raw bytes; align secret and encoding; temporarily accept old and new secrets during rotation.
**Prevent:** a documented rotation procedure with an overlap window; a test with the provider's sample payload.

### 5. LLM costs doubled this week, but traffic is flat.
**First checks:** tokens per request (input vs output) in traces; cache hit rate; which prompt or model version is live; agent step counts.
**Likely causes:** more chunks per prompt (k or chunk size changed); the cache key changed (always missing); an agent loop that uses more steps; a switch to a bigger model; a client retrying aggressively.
**Fix:** roll back the change; fix the cache key; cap steps and output tokens.
**Prevent:** a cost-per-request metric with an alarm; a budget alert; include cost in the eval report.

### 6. The agent sometimes calls `create_ticket` twice for one request.
**First checks:** traces for duplicate tool calls; client retries; network timeouts around the API call.
**Likely causes:** the client retried after a timeout while the first call had succeeded; the model repeated the tool call; no idempotency.
**Fix:** use an idempotency key per pending action; dedupe tool calls within one turn.
**Prevent:** idempotency on every write endpoint; tests that retry the same request.

### 7. The Docker build on CI fails with "No matching distribution found".
**First checks:** the exact package and version; the Python version in the image vs local; the CPU architecture (arm64 vs amd64).
**Likely causes:** a version that has no wheel for the image's Python or platform; a private index not configured in CI; a pinned version that was yanked.
**Fix:** align the Python versions; pick a compatible version; build for the right platform (`--platform linux/amd64`).
**Prevent:** a lock file generated for the target platform; the same base image locally and in CI.

### 8. A customer's security team reports that the copilot showed another customer's order.
**First checks (incident — treat as P1):** the trace of that conversation; which customer ID the tool used and where it came from; access logs.
**Likely causes:** the model chose the customer ID from user text (authorization in the prompt, not in code); a cache keyed without the user ID; a shared session.
**Mitigate:** disable the order tool now; inform the customer as agreed in the incident process.
**Fix:** take the customer ID only from the verified token; add the user ID to cache keys; add tests that try cross-customer access.
**Prevent:** authorization checks in the API layer, not only in the copilot; red-team cases in the eval suite.

### 9. Terraform `apply` in CI fails with `AccessDenied` after a refactor.
**First checks:** the exact action and resource in the error; which role CI assumed (log line); what changed in the code.
**Likely causes:** a new resource type that the deploy role has no permission for; a renamed resource, so Terraform wants to delete and create; a new region.
**Fix:** add the minimal permission for that action/resource; use `moved` blocks for renames.
**Prevent:** run `terraform plan` in pull requests; keep the deploy-role policy in code and review it.

### 10. Latency p95 jumped from 2 s to 9 s for chat requests.
**First checks:** span timings (retrieval vs LLM vs tools); provider status page; cold starts; the Orders API latency.
**Likely causes:** provider slowness or throttling; Lambda cold starts after a bigger image; a tool call to a slow dependency; more agent steps; a missing database index after a migration.
**Fix:** a fallback model or a timeout with a graceful message; a circuit breaker on slow tools; restore the index; provisioned concurrency if cold starts dominate.
**Prevent:** an SLO alarm on p95; spans for every dependency; load tests before releases.
