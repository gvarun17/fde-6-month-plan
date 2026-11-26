# Week 03 · Day 4 (Thursday) — Call an API from Python · Query parameters, pagination and retries

**Goal:** Part A: Use `requests` with a timeout, status checks and JSON parsing. Part B: Write a reusable API client function with retries and pagination.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Call an API from Python]** In `brightline-tools`, activate the venv and `pip install requests`.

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

5. **[Part B — Query parameters, pagination and retries]** Create `brightline/http.py`:
   ```python
   import time, logging, requests

   log = logging.getLogger(__name__)
   RETRY_CODES = {429, 500, 502, 503, 504}

   def get_json(url, params=None, retries=3, timeout=10, session=None):
       s = session or requests.Session()
       for attempt in range(retries + 1):
           try:
               r = s.get(url, params=params, timeout=timeout)
               if r.status_code in RETRY_CODES and attempt < retries:
                   wait = float(r.headers.get("Retry-After", 2 ** attempt))
                   log.warning("status %s, retry in %.0fs", r.status_code, wait)
                   time.sleep(wait)
                   continue
               r.raise_for_status()
               return r.json()
           except (requests.ConnectionError, requests.Timeout):
               if attempt == retries:
                   raise
               time.sleep(2 ** attempt)
   ```

6. Fetch 3 pages of repos: `get_json("https://api.github.com/orgs/python/repos", {"per_page": 5, "page": p})` for p = 1..3. Print the names. Make sure no name repeats.

7. Fetch FX rates: `get_json("https://api.frankfurter.app/latest", {"from": "USD", "to": "EUR,INR"})`. (If the URL changed, check https://frankfurter.dev for the current one.)

## Check that it works

```bash
# Part A
python scratch_github.py
# Part B
python -c "from brightline.http import get_json; d=get_json('https://api.frankfurter.app/latest',{'from':'USD','to':'EUR,INR'}); print(sorted(d['rates']))"
```

**Expected result:** Part A: `python/cpython True <a number below 60>` (unauthenticated GitHub calls allow 60 per hour). Part B: `['EUR', 'INR']`

**Done when:** Part A: Your script handles 200, 404 and timeout cases without a traceback. Part B: Pagination returns 15 different repo names and the FX call returns EUR and INR rates.

[← Back to week 03](../README.md)
