# Week 19 · Day 1 (Monday) — Create a safe AWS account

**Goal:** Set up the account with MFA, budgets and a non-root admin.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. Signing up needs a payment card for identity checks. Create the account this week, not earlier, so the 6-month Free plan covers weeks 19–26 and your job search.

## Steps

1. Sign up at https://aws.amazon.com/free/ and choose the **Free plan**. Use a dedicated email address.

2. Turn on MFA for the root user (Security credentials → Assign MFA device). Use an authenticator app.

3. Billing → Budgets → create a **zero-spend budget** and a **monthly cost budget of $10** with email alerts at 50%, 80% and 100%.

4. Enable **IAM Identity Center** in your home region. Create a user for yourself, a permission set `AdministratorAccess`, and assign it to your account. Set up MFA for this user.

5. Sign out of root. Sign in with the Identity Center portal URL from now on.

## Check that it works

```text
(manual) Billing → Budgets shows 2 budgets; IAM → root user shows MFA: Assigned
```

**Expected result:** Two budgets with alerts and MFA on both root and your admin user.

**Done when:** You never need root again for this course.

[← Back to week 19](../README.md)
