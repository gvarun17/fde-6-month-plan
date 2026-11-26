# Week 06 · Day 5 (Friday) — Capstone 1, part 2 — tests, report and publish

**Goal:** Finish Capstone 1 to portfolio quality.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Mock the FX API in a test with `monkeypatch`:
   ```python
   def test_usd_to_eur(monkeypatch):
       import brightline.fx as fx
       monkeypatch.setattr(fx, "get_json", lambda *a, **k: {"rates": {"EUR": 0.5}})
       fx._cache.clear()
       assert fx.usd_to("EUR") == 0.5
   ```

2. Add `--report out.md` to write a Markdown report: a table of the top 10 accounts by revenue with score, and a short "Risks" section.

3. Write the project README: problem, how to install, how to run, example output, design choices, limitations.

4. Run `ruff check .` and `pytest -q`. Tag the release: `git tag v1.0 && git push --tags`.

5. Add the project to the Projects table in your `fde-portfolio` README.

## Check that it works

```bash
pytest -q && python -m brightline.cli --report reports/account-health.md && head -20 reports/account-health.md
```

**Expected result:** All tests pass, and the report starts with a title and a Markdown table of 10 accounts.

**Done when:** Capstone 1 is on GitHub with a README, tests that run offline, and a sample report.

[← Back to week 06](../README.md)
