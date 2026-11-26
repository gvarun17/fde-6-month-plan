# Week 02 — Python: basics, data structures, functions and files

**Phase:** Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)  
**Dates:** Mon 07 Dec 2026 to Sun 13 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Python is the main language in FDE job posts. You use it to connect systems, clean customer data,
call AI models and write small tools fast. This week you write your first programs. You learn how a
program stores values, makes decisions and repeats work. Every later week builds on these basics.

Customer data arrives as files and JSON. You must load it, group it, and turn it into answers.
This week you learn the four core data structures, write reusable functions, read and write CSV and JSON
safely, handle bad data without crashing, and manage packages in a virtual environment. These are the
daily tools of an FDE.

## Learning objectives

At the end of this week, you can:

- Run Python in the interactive shell (REPL) and as a script file.
- Use variables and the basic types: int, float, str and bool.
- Format output with f-strings and read input from the user and from the command line.
- Write decisions with if / elif / else and comparison operators.
- Repeat work with for and while loops, and use range().
- Read a Python error message (traceback) and fix the bug.
- Choose between list, dict, set and tuple for a task.
- Write functions with parameters, default values and return values.
- Read CSV files with `csv.DictReader` and write JSON with `json.dump`.
- Handle bad input with try / except and raise your own errors.
- Create a virtual environment and install packages with pip and a requirements file.

## Study content

### What a program is

A **program** is a list of instructions. Python reads the instructions from top to bottom.
You can run Python in two ways. The **REPL** (type `python3`) runs one line at a time. It is good for tests.
A **script** is a `.py` file that you run with `python3 file.py`. Scripts are for real work.

### Variables and types

A **variable** is a name for a value: `price = 19.99`. The value has a **type**.
`int` is a whole number (`5`). `float` is a decimal number (`19.99`). `str` is text (`"Standard"`).
`bool` is `True` or `False`. Use `type(x)` to see the type. Convert with `int("5")`, `float("2.5")`, `str(10)`.
Text from a file or from the user is always `str`. You must convert it before you calculate.

### Strings and f-strings

A **string** is text in quotes. Useful methods: `.strip()` removes spaces, `.lower()` and `.upper()`
change case, `.split(",")` cuts text into a list, `.replace("$", "")` replaces text.
An **f-string** puts values into text: `f"Total: {total:.2f}"` prints the total with 2 decimals.

### Decisions

`if` runs a block only when a test is `True`. `elif` tests another case. `else` runs when no test is true.
Comparison operators: `==`, `!=`, `<`, `<=`, `>`, `>=`. Join tests with `and`, `or`, `not`.
Python uses **indentation** (4 spaces) to show which lines belong to a block. Wrong indentation is an error.

### Loops

A `for` loop repeats once for each item: `for line in lines:`. `range(5)` gives 0, 1, 2, 3, 4.
A `while` loop repeats while a test is true. Use `break` to stop a loop early and `continue` to skip to
the next item. Make sure a `while` loop can end, or the program never stops (press `Ctrl+C`).

### Errors and tracebacks

When Python cannot continue, it prints a **traceback**. Read it from the **bottom**. The last line gives the
error type and message, for example `ValueError: could not convert string to float: 'two'`.
The lines above show the file and the line number. Common types: `SyntaxError`, `NameError` (unknown name),
`TypeError` (wrong type), `ValueError` (wrong value), `IndexError`, `KeyError`, `FileNotFoundError`.

### Lists and tuples

A **list** holds items in order: `modes = ["Standard", "Same Day"]`. You can change it: `.append()`, `.sort()`.
Index from 0: `modes[0]`. Slices: `modes[1:3]`. A **tuple** is like a list but you cannot change it:
`point = (40.7, -74.0)`. Use tuples for fixed groups of values.

### Dictionaries and sets

A **dict** maps keys to values: `counts = {"Delivered": 4489}`. Read with `counts["Delivered"]` or
`counts.get("Lost", 0)`. Loop with `for key, value in counts.items():`. Dicts are the best tool to count and group.
A **set** holds unique items: `set(customer_ids)` removes repeats. `collections.Counter` counts items for you.

### Functions

A **function** is a named block of code that you can reuse. `def line_revenue(price, qty, discount=0.0):`
defines it. `return` sends a result back. Give functions clear names and one job each. Add a **docstring**
(a string on the first line) that says what the function does. Small functions are easy to test.

### Files: CSV and JSON

Use `with open(path) as f:` so Python closes the file for you. The `csv` module reads CSV correctly,
also when a value contains a comma in quotes. `csv.DictReader` gives each row as a dict with the header names.
**JSON** is the main data format of web APIs. `json.dump(obj, f, indent=2)` writes it. `json.load(f)` reads it.
Python dicts and lists map directly to JSON objects and arrays.

### Exceptions

`try:` runs code that can fail. `except ValueError:` handles one type of error. Catch only errors that you
expect, and log or count them. Do not hide all errors with a bare `except:`. Use `raise ValueError("...")`
to stop with a clear message when input is wrong. In customer work, bad rows are normal: count them, report them,
and continue.

### Virtual environments and pip

A **virtual environment** (venv) is a private folder of packages for one project.
`python3 -m venv .venv` creates it. `source .venv/bin/activate` turns it on. `pip install requests` installs a package.
`pip freeze > requirements.txt` records the versions. Another person runs `pip install -r requirements.txt`
to get the same setup. Never commit the `.venv` folder.

## Diagrams

### How Python runs a script

```mermaid
flowchart TD
  A["python3 shipping_fee.py Standard 300"] --> B["Read arguments (sys.argv)"]
  B --> C{"mode == 'Standard'?"}
  C -- yes --> D{"total > 250?"}
  D -- yes --> E["fee = 0"]
  D -- no --> F["fee = 9.95"]
  C -- no --> G["look up other modes"]
  E --> H["print(f'Fee: {fee:.2f}')"]
  F --> H
  G --> H
```

### A for loop over file lines

```mermaid
flowchart LR
  A["open file"] --> B["skip header"]
  B --> C["next line"]
  C --> D{"line exists?"}
  D -- yes --> E["split by comma, test status"] --> F["count += 1 if Cancelled"] --> C
  D -- no --> G["print count"]
```

### Pick a data structure

```mermaid
flowchart TD
  A{"What do you need?"} --> B["Ordered items, can change"] --> L["list"]
  A --> C["Look up a value by a key"] --> D["dict"]
  A --> E["Unique items only"] --> S["set"]
  A --> F["Fixed group of values"] --> T["tuple"]
```

### Load → validate → aggregate → save

```mermaid
flowchart LR
  A["CSV file"] -->|csv.DictReader| B["rows (dicts)"]
  B --> C{"valid row?"}
  C -- no --> X["bad_rows += 1"]
  C -- yes --> D["update dict totals"]
  D --> E["summary dict"] -->|json.dump| F["summary.json"]
```

## Resources (free, official docs first)

- [The Python Tutorial (official)](https://docs.python.org/3/tutorial/) — sections 3 and 4
- [Python docs: Built-in types (str methods)](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python docs: Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [VS Code: Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
- [Automate the Boring Stuff with Python (free online)](https://automatetheboringstuff.com/) — chapters 1–3
- [Python Tutorial: Data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Tutorial: Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python docs: csv module](https://docs.python.org/3/library/csv.html)
- [Python docs: json module](https://docs.python.org/3/library/json.html)
- [Python docs: venv](https://docs.python.org/3/library/venv.html)
- [Python Packaging User Guide: Installing packages](https://packaging.python.org/en/latest/tutorials/installing-packages/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | REPL and your first script · Types, conversion and f-strings | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Decisions: the shipping fee rules · Loops over a customer file | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Read tracebacks and fix bugs · Count and group with dicts and sets | [labs/day-3.md](labs/day-3.md) |
| Thursday | Functions for revenue · Read CSV, write JSON | [labs/day-4.md](labs/day-4.md) |
| Friday | Handle bad customer data · Virtual environment and packages | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 2` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Intensive week.** This week holds two weeks of the original plan. Each day has a Part A and a Part B (about 5 hours together). Use Sunday for overflow, and skip the optional reading in the resources if you run late.
