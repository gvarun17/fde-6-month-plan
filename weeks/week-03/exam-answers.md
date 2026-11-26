# Week 03 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What is the type of the value `"42"`?** → str

Quotes make it a string. Convert it with `int("42")` before you calculate.

### Q2 — Answer: C

**What does `10 // 4` return?** → 2

`//` is floor division. `/` gives 2.5 and `%` gives the remainder 2.

### Q3 — Answer: A

**Which line prints `Total: 97.20` when total = 97.2?** → print(f"Total: {total:.2f}")

An f-string with `:.2f` formats the float with 2 decimals.

### Q4 — Answer: D

**Where do you start reading a traceback?** → The last line

The last line has the error type and message.

### Q5 — Answer: D

**What is wrong: `if x > 5 print(x)`?** → Missing colon and indentation

An if statement needs `:` and an indented block.

### Q6 — Answer: A

**`range(1, 4)` gives:** → 1, 2, 3

The stop value is not included.

### Q7 — Answer: D

**Which error does `float("two")` raise?** → ValueError

The type (str) is acceptable, but the value cannot be converted, so it is a ValueError.

### Q8 — Answer: C

**What does `"  Ana ".strip()` return?** → "Ana"

`strip()` removes spaces at both ends.

### Q9 — Answer: C

**What does `sys.argv[1]` contain for `python3 app.py Standard 300`?** → "Standard"

`sys.argv[0]` is the script name. Arguments start at index 1 and are always strings.

### Q10 — Answer: A

**Which keyword skips to the next loop item?** → continue

`continue` skips the rest of this iteration. `break` ends the loop.

## Practical — how to grade it

Correct counts: Standard 3058, Second Class 971, First Class 723, Same Day 248. 248 / 5000 = 4.96%, printed as 5.0%.
Give full marks when all five numbers are right and the script uses a loop, not hard-coded numbers.
