# Week 13 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**Which identity should you use for daily AWS work?** → An Identity Center (or IAM) admin with MFA

Root is for a few account tasks only.

### Q2 — Answer: B

**What is a region?** → A geographic area with several availability zones

Each region has multiple isolated AZs.

### Q3 — Answer: C

**In IAM, if no policy allows an action, the result is:** → Deny

Default deny.

### Q4 — Answer: C

**What gives temporary credentials to a Lambda function?** → An IAM role

Services assume roles.

### Q5 — Answer: D

**Under the shared responsibility model, who configures your S3 bucket permissions?** → You

Customers secure what they put in the cloud.

### Q6 — Answer: A

**Why enable S3 versioning?** → To recover overwritten or deleted objects

Versioning keeps old versions.

### Q7 — Answer: D

**A stopped EC2 instance:** → Can still cost money for its EBS storage

Terminate it when finished.

### Q8 — Answer: A

**What is the benefit of Session Manager?** → Shell access without opening port 22 or managing SSH keys

Access is controlled by IAM and logged.

### Q9 — Answer: C

**What should you create before building anything in a new account?** → Budget alerts

Budgets warn you early about cost.

### Q10 — Answer: D

**Least privilege means:** → Grant only the permissions needed for the task

It limits damage from mistakes and attacks.

## Practical — how to grade it

Pass when every item has evidence. `AccountMFAEnabled` = 1 and `AccountAccessKeysPresent` = 0 are required.
