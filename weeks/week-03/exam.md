# Week 03 exam — Python I: values, decisions and loops

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 3`

## Multiple-choice questions

### Q1. What is the type of the value `"42"`?

- A) int
- B) str
- C) float
- D) bool

### Q2. What does `10 // 4` return?

- A) 3
- B) 2.5
- C) 2
- D) 1

### Q3. Which line prints `Total: 97.20` when total = 97.2?

- A) print(f"Total: {total:.2f}")
- B) print(Total: total)
- C) print(f"Total: total")
- D) print("Total: " + total)

### Q4. Where do you start reading a traceback?

- A) The middle
- B) Tracebacks have no order
- C) The first line
- D) The last line

### Q5. What is wrong: `if x > 5 print(x)`?

- A) Nothing
- B) `>` is invalid
- C) Missing quotes
- D) Missing colon and indentation

### Q6. `range(1, 4)` gives:

- A) 1, 2, 3
- B) 1, 2, 3, 4
- C) 0, 1, 2, 3
- D) 4, 3, 2, 1

### Q7. Which error does `float("two")` raise?

- A) TypeError
- B) NameError
- C) KeyError
- D) ValueError

### Q8. What does `"  Ana ".strip()` return?

- A) "ana"
- B) "Ana "
- C) "Ana"
- D) "  Ana"

### Q9. What does `sys.argv[1]` contain for `python3 app.py Standard 300`?

- A) "300"
- B) 300
- C) "Standard"
- D) "app.py"

### Q10. Which keyword skips to the next loop item?

- A) continue
- B) pass
- C) return
- D) break

## Hands-on practical

### Ship-mode report with loops

Write `ship_report.py`. Read `orders.csv` with a loop (no extra libraries). Print the number of orders for each of the 4 ship modes, and the percent of all orders that are Same Day.

**Steps:**

1. Use four counter variables, one per ship mode.
2. Skip the header line.
3. Print each count and the percent with one decimal place.

**Check:**

```bash
python3 ship_report.py
```

**Pass when:** Output shows Standard 3058, Second Class 971, First Class 723, Same Day 248 and Same Day 5.0%.
