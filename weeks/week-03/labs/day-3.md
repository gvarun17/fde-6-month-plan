# Week 03 · Day 3 (Wednesday) — Debug and lint · HTTP with curl

**Goal:** Part A: Use a debugger and a linter on your package. Part B: See raw requests and responses, status codes and headers.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Debug and lint]** In VS Code, open `cli.py`. Click left of the line `print(len(orders))` to set a breakpoint.

2. Open Run and Debug → create a `launch.json` for **Python: Module**, module `brightline.cli`, args `["--year", "2024"]`. Press F5.

3. When it stops, look at `orders` in the Variables panel. Step over with F10.

4. Run the linter: `ruff check .` and fix every warning. Run `ruff format .`.

5. Commit: `Add CLI, tests and lint fixes`. Push the repo to GitHub as `brightline-tools`.

6. **[Part B — HTTP with curl]** Show response headers and body: `curl -i https://api.github.com/zen`.

7. Show only the status code: `curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/repos/python/cpython`.

8. Get a 404 on purpose: same command with `/repos/python/no-such-repo-xyz`.

9. Send JSON with POST to an echo service:
   ```bash
   curl -s -X POST https://httpbin.org/post \
     -H "Content-Type: application/json" \
     -d '{"order_id": 42, "status": "Shipped"}'
   ```
   Find your JSON in the `json` field of the answer.

10. Look at rate-limit headers: `curl -sI https://api.github.com/users/octocat | grep -i ratelimit`.

## Check that it works

```bash
# Part A
ruff check . && pytest -q
# Part B
curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/repos/python/cpython
curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/repos/python/no-such-repo-xyz
```

**Expected result:** Part A: `All checks passed!` and all tests pass. Part B: `200` then `404`.

## Clean-up

- Nothing to clean. httpbin.org is a public test service; if it is down, use https://postman-echo.com/post.

**Done when:** Part A: You stopped at a breakpoint, ruff reports no problems, and the repo is on GitHub. Part B: You can explain every part of the `curl -i` output: status line, headers, blank line, body.

[← Back to week 03](../README.md)
