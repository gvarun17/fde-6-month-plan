# Week 01 · Day 1 (Monday) — Set up your terminal and editor · Move around and manage files

**Goal:** Part A: Open a working Linux-style terminal and install VS Code. Part B: Create the course folder tree and practise the core file commands.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Set up your terminal and editor]** **Windows:** Open PowerShell as Administrator. Run `wsl --install`. Restart the computer. Open "Ubuntu" from the Start menu. Create a Linux user name and password when asked.

2. **macOS:** Open Finder → Applications → Utilities → Terminal. Keep it in the Dock.

3. Download and install VS Code from https://code.visualstudio.com/. On Windows, also install the **WSL** extension in VS Code.

4. In the terminal, type `echo "hello"` and press Enter. The shell prints `hello`.

5. Type `whoami` to see your user name. Type `date` to see the date.

6. Update the package list (Ubuntu/WSL only):
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

7. **[Part B — Move around and manage files]** Show where you are: `pwd`.

8. Go to your home folder and make the course folders:
   ```bash
   cd ~
   mkdir -p fde/notes fde/projects fde/scratch
   ls fde
   ```

9. Create an empty file: `touch fde/notes/week-01.md`.

10. Copy, rename and delete:
   ```bash
   cd ~/fde
   cp notes/week-01.md scratch/test.md
   mv scratch/test.md scratch/renamed.md
   ls scratch
   rm scratch/renamed.md
   ```

11. Use `ls -la` to see hidden files and sizes. Use `cd ..` to go up one folder.

12. Open the notes file in VS Code: `code notes/week-01.md`. Write three commands you learned today. Save.

## Check that it works

```bash
# Part A
echo $SHELL
uname -s
# Part B
ls ~/fde
```

**Expected result:** Part A: A shell path such as `/bin/bash` or `/bin/zsh`, then `Linux` (WSL) or `Darwin` (macOS). Part B: `notes  projects  scratch` (order can be different).

**Done when:** Part A: You can open the terminal, run `echo`, `whoami` and `date`, and VS Code opens. Part B: The three folders exist and `notes/week-01.md` has your notes.

[← Back to week 01](../README.md)
