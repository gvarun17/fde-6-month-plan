# Week 01 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: D

**Which command shows the folder you are in now?** → pwd

`pwd` means print working directory. `ls` lists files, `cd` changes folder, `whoami` shows the user.

### Q2 — Answer: C

**What does `..` mean in a path?** → The parent folder

`..` is the folder one level above. `.` is the current folder, `~` is home and `/` is root.

### Q3 — Answer: C

**You are in `/home/ana`. Which path is relative?** → data/orders.csv

A relative path does not start with `/` or `~`. It starts from the current folder.

### Q4 — Answer: D

**Which command counts the lines in a file?** → wc -l file

`wc -l` counts lines. `cat -n` adds line numbers but does not give a total.

### Q5 — Answer: A

**What does the pipe symbol `|` do?** → Sends the output of one command to the next command

A pipe connects the output (stdout) of the left command to the input (stdin) of the right command.

### Q6 — Answer: B

**`uniq -c` gives wrong counts. What did you probably forget?** → To use `sort` before `uniq`

`uniq` only joins lines that are next to each other. You must `sort` first.

### Q7 — Answer: C

**Which command overwrites `out.txt` with the output?** → cmd > out.txt

`>` creates or overwrites. `>>` appends. `<` reads input from a file.

### Q8 — Answer: D

**In a CSV file, what is the first line usually?** → The header with column names

The first line usually holds the column names. That is why `wc -l` is one more than the row count.

### Q9 — Answer: B

**Which tool gives Windows users a real Ubuntu terminal for free?** → WSL

WSL (Windows Subsystem for Linux) runs Ubuntu inside Windows.

### Q10 — Answer: A

**What does `cut -d, -f6 orders.csv` do?** → Prints column 6, using a comma as separator

`-d,` sets the delimiter to a comma and `-f6` selects field 6.

## Practical — how to grade it

Region is column 7. One correct answer:

```bash
tail -n +2 data/customers.csv | cut -d, -f7 | sort | uniq -c > ~/fde/notes/region_counts.txt
```

Expected: `202 Central`, `209 East`, `253 South`, `336 West`. Give full marks if the numbers match.
