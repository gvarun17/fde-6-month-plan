# Week 05 · Day 5 (Friday) — Debug and lint

**Goal:** Use a debugger and a linter on your package.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In VS Code, open `cli.py`. Click left of the line `print(len(orders))` to set a breakpoint.

2. Open Run and Debug → create a `launch.json` for **Python: Module**, module `brightline.cli`, args `["--year", "2024"]`. Press F5.

3. When it stops, look at `orders` in the Variables panel. Step over with F10.

4. Run the linter: `ruff check .` and fix every warning. Run `ruff format .`.

5. Commit: `Add CLI, tests and lint fixes`. Push the repo to GitHub as `brightline-tools`.

## Check that it works

```bash
ruff check . && pytest -q
```

**Expected result:** `All checks passed!` and all tests pass.

**Done when:** You stopped at a breakpoint, ruff reports no problems, and the repo is on GitHub.

[← Back to week 05](../README.md)
