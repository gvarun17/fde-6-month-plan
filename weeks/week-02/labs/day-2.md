# Week 02 · Day 2 (Tuesday) — Connect to GitHub with SSH and push

**Goal:** Create a GitHub account and push your repository.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create a free account at https://github.com. Use a professional user name (for example `firstname-lastname`).

2. Create an SSH key and copy the public part:
   ```bash
   ssh-keygen -t ed25519 -C "you@example.com"
   cat ~/.ssh/id_ed25519.pub
   ```
   Press Enter to accept the default file. Set a passphrase.

3. On GitHub: Settings → SSH and GPG keys → New SSH key. Paste the public key (the `.pub` text only).

4. Test: `ssh -T git@github.com`. Type `yes` the first time.

5. On GitHub create a new **empty** repository named `learning-log` (no README).

6. Connect and push:
   ```bash
   git remote add origin git@github.com:<your-user>/learning-log.git
   git push -u origin main
   ```

## Check that it works

```bash
ssh -T git@github.com; git remote -v
```

**Expected result:** `Hi <your-user>! You've successfully authenticated...` and two `origin` lines.

**Done when:** Your three commits are visible on github.com in the `learning-log` repository.

[← Back to week 02](../README.md)
