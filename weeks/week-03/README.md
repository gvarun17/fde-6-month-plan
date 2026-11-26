# Week 03 — Python I: values, decisions and loops

**Phase:** Phase 1 — Engineering foundations (weeks 1–6)  
**Dates:** Mon 14 Dec 2026 to Sun 20 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Python is the main language in FDE job posts. You use it to connect systems, clean customer data,
call AI models and write small tools fast. This week you write your first programs. You learn how a
program stores values, makes decisions and repeats work. Every later week builds on these basics.

## Learning objectives

At the end of this week, you can:

- Run Python in the interactive shell (REPL) and as a script file.
- Use variables and the basic types: int, float, str and bool.
- Format output with f-strings and read input from the user and from the command line.
- Write decisions with if / elif / else and comparison operators.
- Repeat work with for and while loops, and use range().
- Read a Python error message (traceback) and fix the bug.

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

## Resources (free, official docs first)

- [The Python Tutorial (official)](https://docs.python.org/3/tutorial/) — sections 3 and 4
- [Python docs: Built-in types (str methods)](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python docs: Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [VS Code: Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
- [Automate the Boring Stuff with Python (free online)](https://automatetheboringstuff.com/) — chapters 1–3

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | REPL and your first script | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Types, conversion and f-strings | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Decisions: the shipping fee rules | [labs/day-3.md](labs/day-3.md) |
| Thursday | Loops over a customer file | [labs/day-4.md](labs/day-4.md) |
| Friday | Read tracebacks and fix bugs | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 3` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
