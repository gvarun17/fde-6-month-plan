# Week 06 · Day 3 (Wednesday) — Query parameters, pagination and retries

**Goal:** Write a reusable API client function with retries and pagination.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `brightline/http.py`:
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

2. Fetch 3 pages of repos: `get_json("https://api.github.com/orgs/python/repos", {"per_page": 5, "page": p})` for p = 1..3. Print the names. Make sure no name repeats.

3. Fetch FX rates: `get_json("https://api.frankfurter.app/latest", {"from": "USD", "to": "EUR,INR"})`. (If the URL changed, check https://frankfurter.dev for the current one.)

## Check that it works

```bash
python -c "from brightline.http import get_json; d=get_json('https://api.frankfurter.app/latest',{'from':'USD','to':'EUR,INR'}); print(sorted(d['rates']))"
```

**Expected result:** `['EUR', 'INR']`

**Done when:** Pagination returns 15 different repo names and the FX call returns EUR and INR rates.

[← Back to week 06](../README.md)
