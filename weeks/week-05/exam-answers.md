# Week 05 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What makes a folder a regular Python package?** → An `__init__.py` file

`__init__.py` marks a regular package (namespace packages exist but are less common).

### Q2 — Answer: B

**What does `@dataclass` generate for you?** → `__init__`, `__repr__` and `__eq__`

Dataclasses auto-generate common methods from the field list.

### Q3 — Answer: D

**Which file name does pytest find automatically?** → test_metrics.py

pytest collects files named `test_*.py` or `*_test.py`.

### Q4 — Answer: B

**What is `tmp_path` in pytest?** → A fixture that gives a temporary folder

It isolates file tests from real data.

### Q5 — Answer: D

**Which log level is for normal progress messages?** → INFO

INFO is for normal events. DEBUG is for detail, WARNING/ERROR for problems.

### Q6 — Answer: C

**Do type hints stop a program from running with a wrong type?** → No, tools check them, Python does not enforce them at run time

Hints are for tools and readers.

### Q7 — Answer: B

**`python -m brightline.cli` does what?** → Runs the module cli inside package brightline

`-m` runs a module by its import name.

### Q8 — Answer: C

**Why write a test when you fix a bug?** → So the bug cannot come back without a failing test

This is a regression test.

### Q9 — Answer: C

**What does `frozen=True` in a dataclass do?** → Makes objects immutable

Assigning to a field raises FrozenInstanceError.

### Q10 — Answer: C

**What does `ruff check .` do?** → Finds style problems and simple bugs

Ruff is a fast linter (and formatter with `ruff format`).

## Practical — how to grade it

Expected output: (572, 13), (701, 13), (955, 13). The tie-break by ID is part of the spec. Full marks need a unit test that does not use the real data file.
