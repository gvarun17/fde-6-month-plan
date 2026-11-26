# Week 01 · Day 1 (Monday) — Set up your terminal and editor

**Goal:** Open a working Linux-style terminal and install VS Code.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **Windows:** Open PowerShell as Administrator. Run `wsl --install`. Restart the computer. Open "Ubuntu" from the Start menu. Create a Linux user name and password when asked.

2. **macOS:** Open Finder → Applications → Utilities → Terminal. Keep it in the Dock.

3. Download and install VS Code from https://code.visualstudio.com/. On Windows, also install the **WSL** extension in VS Code.

4. In the terminal, type `echo "hello"` and press Enter. The shell prints `hello`.

5. Type `whoami` to see your user name. Type `date` to see the date.

6. Update the package list (Ubuntu/WSL only):
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

## Check that it works

```bash
echo $SHELL
uname -s
```

**Expected result:** A shell path such as `/bin/bash` or `/bin/zsh`, then `Linux` (WSL) or `Darwin` (macOS).

**Done when:** You can open the terminal, run `echo`, `whoami` and `date`, and VS Code opens.

[← Back to week 01](../README.md)
