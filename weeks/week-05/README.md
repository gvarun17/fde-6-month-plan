# Week 05 — Python III: modules, classes, tests and command-line tools

**Phase:** Phase 1 — Engineering foundations (weeks 1–6)  
**Dates:** Mon 28 Dec 2026 to Sun 03 Jan 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

At a customer site you deliver tools that other people run and maintain. They must be organized,
tested and easy to use. This week you turn scripts into a small package with classes, automated tests,
a command-line interface and logging. Interviewers for FDE roles check that you write clean, tested,
production-style code, not only scripts that work once.

## Learning objectives

At the end of this week, you can:

- Organize code into modules and a package and run it with `python -m`.
- Model data with classes and `@dataclass`, and add type hints.
- Write and run unit tests with pytest, including fixtures and `tmp_path`.
- Build a command-line tool with argparse and use the logging module.
- Debug with breakpoints in VS Code and lint code with ruff.

## Study content

### Modules and packages

A **module** is one `.py` file. A **package** is a folder of modules with an `__init__.py` file.
`from brightline.metrics import revenue_by_category` imports one function. Run a module of a package with
`python -m brightline.cli`. A clear layout: `brightline/` (code), `tests/` (tests), `pyproject.toml` (project info).

### Classes and dataclasses

A **class** groups data and the functions that work on that data (methods). An **object** is one instance.
`@dataclass` writes the boring parts for you (`__init__`, `__repr__`, `==`).
Example: `@dataclass class Order: order_id: int; status: str; ship_mode: str`.
Use classes when data has clear fields and rules. Use plain functions for simple steps.

### Type hints

**Type hints** say what types a function expects and returns: `def total(items: list[float]) -> float:`.
Python does not enforce them at run time, but editors and tools (mypy, pyright) use them to find bugs early.
They also document your code for the next engineer.

### Testing with pytest

A **unit test** checks one small piece of code. With **pytest**, write functions named `test_...` in files
named `test_*.py`, and use plain `assert`. Run `pytest -q`. A **fixture** gives test data to many tests.
`tmp_path` is a built-in fixture with a temporary folder, so tests never touch real customer files.
Write a test for each bug that you fix, so the bug cannot come back.

### CLI tools and logging

**argparse** reads command-line options: `--status Cancelled`, `--limit 5`. It creates `--help` for free.
**logging** is better than `print` for tools: it has levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`) and can write
to files. Print the result for the user. Log what the program does for the engineer.

### Debugging and linting

A **breakpoint** stops the program on a line so you can see the values of variables. In VS Code, click left of the
line number, then press F5. In the terminal, put `breakpoint()` in the code. A **linter** such as **ruff** finds
unused imports, bad names and simple bugs. `ruff format` makes the code style consistent.

## Diagrams

### Package layout

```mermaid
graph TD
  R["brightline-tools/"] --> P["brightline/ (package)"]
  R --> T["tests/"]
  R --> Y["pyproject.toml"]
  P --> I["__init__.py"]
  P --> D["data.py — load CSV into dataclasses"]
  P --> M["metrics.py — pure functions"]
  P --> C["cli.py — argparse + logging"]
  T --> TM["test_metrics.py"]
  T --> TD["test_data.py"]
```

### Test-driven bug fix loop

```mermaid
flowchart LR
  A["Bug report"] --> B["Write a failing test"] --> C["Fix the code"] --> D["pytest -q: all pass"] --> E["Commit test + fix"]
```

## Resources (free, official docs first)

- [Python Tutorial: Modules](https://docs.python.org/3/tutorial/modules.html)
- [Python Tutorial: Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python docs: dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [pytest: Get started](https://docs.pytest.org/en/stable/getting-started.html)
- [Python docs: argparse tutorial](https://docs.python.org/3/howto/argparse.html)
- [Python docs: Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [Ruff documentation](https://docs.astral.sh/ruff/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Create the brightline package | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Model the data with dataclasses | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Unit tests with pytest | [labs/day-3.md](labs/day-3.md) |
| Thursday | A command-line tool with logging | [labs/day-4.md](labs/day-4.md) |
| Friday | Debug and lint | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 5` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
