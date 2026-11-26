# Week 02 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What is the type of the value `"42"`?** → str

Quotes make it a string. Convert it with `int("42")` before you calculate.

### Q2 — Answer: B

**What does `10 // 4` return?** → 2

`//` is floor division. `/` gives 2.5 and `%` gives the remainder 2.

### Q3 — Answer: B

**Which line prints `Total: 97.20` when total = 97.2?** → print(f"Total: {total:.2f}")

An f-string with `:.2f` formats the float with 2 decimals.

### Q4 — Answer: A

**Where do you start reading a traceback?** → The last line

The last line has the error type and message.

### Q5 — Answer: C

**What is wrong: `if x > 5 print(x)`?** → Missing colon and indentation

An if statement needs `:` and an indented block.

### Q6 — Answer: A

**Which structure is best to count orders per status?** → dict

A dict maps each status (key) to its count (value).

### Q7 — Answer: D

**`set([1, 2, 2, 3])` gives:** → {1, 2, 3}

A set keeps only unique values.

### Q8 — Answer: A

**What does `d.get("x", 0)` do if key `x` is missing?** → Returns 0

`get` returns the default instead of raising an error.

### Q9 — Answer: B

**Why use `with open(...) as f:`?** → Python closes the file automatically

The context manager closes the file even if an error happens.

### Q10 — Answer: B

**What does `csv.DictReader` give for each row?** → A dict keyed by the header names

DictReader uses the first line as keys.

## Practical — how to grade it

**Part A:** Correct counts: Standard 3058, Second Class 971, First Class 723, Same Day 248. 248 / 5000 = 4.96%, printed as 5.0%.
Give full marks when all five numbers are right and the script uses a loop, not hard-coded numbers.

**Part B:** Expected: Technology 4989672.10, Furniture 4080905.10, Office Supplies 470025.28. Small rounding differences (±0.01) are acceptable. Full marks if the order and the JSON file are correct.
