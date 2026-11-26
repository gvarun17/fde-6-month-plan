# Week 06 · Day 2 (Tuesday) — Call an API from Python

**Goal:** Use `requests` with a timeout, status checks and JSON parsing.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `brightline-tools`, activate the venv and `pip install requests`.

2. Create `scratch_github.py`:
   ```python
   import requests

   r = requests.get("https://api.github.com/repos/python/cpython",
                    headers={"Accept": "application/vnd.github+json"}, timeout=10)
   r.raise_for_status()
   repo = r.json()
   print(repo["full_name"], repo["stargazers_count"] > 10000, r.headers.get("X-RateLimit-Remaining"))
   ```

3. Run it. Then change the URL to a repo that does not exist. Catch `requests.HTTPError` and print the status code.

4. Set `timeout=0.001` and catch `requests.Timeout`. Set it back to 10.

## Check that it works

```bash
python scratch_github.py
```

**Expected result:** `python/cpython True <a number below 60>` (unauthenticated GitHub calls allow 60 per hour).

**Done when:** Your script handles 200, 404 and timeout cases without a traceback.

[← Back to week 06](../README.md)
