# Week 01 exam — Computers, files and the terminal

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 1`

## Multiple-choice questions

### Q1. Which command shows the folder you are in now?

- A) ls
- B) whoami
- C) cd
- D) pwd

### Q2. What does `..` mean in a path?

- A) The home folder
- B) The root folder
- C) The parent folder
- D) The current folder

### Q3. You are in `/home/ana`. Which path is relative?

- A) ~/data
- B) /home/ana/data
- C) data/orders.csv
- D) /data

### Q4. Which command counts the lines in a file?

- A) head -n file
- B) cat -n file
- C) sort -c file
- D) wc -l file

### Q5. What does the pipe symbol `|` do?

- A) Sends the output of one command to the next command
- B) Writes output to a file
- C) Deletes a file
- D) Runs two commands at the same time

### Q6. `uniq -c` gives wrong counts. What did you probably forget?

- A) To use `grep`
- B) To use `sort` before `uniq`
- C) To use `head`
- D) To use `wc`

### Q7. Which command overwrites `out.txt` with the output?

- A) cmd >> out.txt
- B) cmd < out.txt
- C) cmd > out.txt
- D) cmd | out.txt

### Q8. In a CSV file, what is the first line usually?

- A) A comment
- B) A blank line
- C) The total row
- D) The header with column names

### Q9. Which tool gives Windows users a real Ubuntu terminal for free?

- A) Paint
- B) WSL
- C) PowerShell ISE
- D) Command Prompt

### Q10. What does `cut -d, -f6 orders.csv` do?

- A) Prints column 6, using a comma as separator
- B) Deletes column 6
- C) Sorts by column 6
- D) Counts 6 lines

## Hands-on practical

### Customers per region

Use only terminal commands. Count how many customers live in each region. Save the result to `~/fde/notes/region_counts.txt`.

**Steps:**

1. Find the column number of `region` in `data/customers.csv`.
2. Skip the header, cut the region column, sort, and count.
3. Redirect the output to the file.
4. Show the file with `cat`.

**Check:**

```bash
cat ~/fde/notes/region_counts.txt
```

**Pass when:** The file shows Central 202, East 209, South 253 and West 336.
