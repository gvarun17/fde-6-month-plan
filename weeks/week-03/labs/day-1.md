# Week 03 · Day 1 (Monday) — REPL and your first script

**Goal:** Run Python interactively and run a script that reads input.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Install the VS Code **Python** extension (by Microsoft).

2. Open the REPL: `python3`. Type `2 + 3`, `10 / 4`, `10 // 4`, `10 % 4`, `2 ** 10`. Type `exit()` to leave.

3. Create the folder `~/fde/projects/python-basics` and open it in VS Code: `code ~/fde/projects/python-basics`.

4. Create `hello.py`:
   ```python
   name = input("What is your name? ")
   print(f"Hello, {name}!")
   ```

5. Run it: `python3 hello.py`. Type your name.

## Check that it works

```bash
cd ~/fde/projects/python-basics && echo Ana | python3 hello.py
```

**Expected result:** `What is your name? Hello, Ana!`

**Done when:** The REPL works and `hello.py` greets you by name.

[← Back to week 03](../README.md)
