# Week 06 · Day 1 (Monday) — HTTP with curl

**Goal:** See raw requests and responses, status codes and headers.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Show response headers and body: `curl -i https://api.github.com/zen`.

2. Show only the status code: `curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/repos/python/cpython`.

3. Get a 404 on purpose: same command with `/repos/python/no-such-repo-xyz`.

4. Send JSON with POST to an echo service:
   ```bash
   curl -s -X POST https://httpbin.org/post \
     -H "Content-Type: application/json" \
     -d '{"order_id": 42, "status": "Shipped"}'
   ```
   Find your JSON in the `json` field of the answer.

5. Look at rate-limit headers: `curl -sI https://api.github.com/users/octocat | grep -i ratelimit`.

## Check that it works

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/repos/python/cpython
curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/repos/python/no-such-repo-xyz
```

**Expected result:** `200` then `404`.

## Clean-up

- Nothing to clean. httpbin.org is a public test service; if it is down, use https://postman-echo.com/post.

**Done when:** You can explain every part of the `curl -i` output: status line, headers, blank line, body.

[← Back to week 06](../README.md)
