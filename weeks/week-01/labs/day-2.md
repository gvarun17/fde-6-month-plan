# Week 01 · Day 2 (Tuesday) — Move around and manage files

**Goal:** Create the course folder tree and practise the core file commands.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Show where you are: `pwd`.

2. Go to your home folder and make the course folders:
   ```bash
   cd ~
   mkdir -p fde/notes fde/projects fde/scratch
   ls fde
   ```

3. Create an empty file: `touch fde/notes/week-01.md`.

4. Copy, rename and delete:
   ```bash
   cd ~/fde
   cp notes/week-01.md scratch/test.md
   mv scratch/test.md scratch/renamed.md
   ls scratch
   rm scratch/renamed.md
   ```

5. Use `ls -la` to see hidden files and sizes. Use `cd ..` to go up one folder.

6. Open the notes file in VS Code: `code notes/week-01.md`. Write three commands you learned today. Save.

## Check that it works

```bash
ls ~/fde
```

**Expected result:** `notes  projects  scratch` (order can be different).

**Done when:** The three folders exist and `notes/week-01.md` has your notes.

[← Back to week 01](../README.md)
