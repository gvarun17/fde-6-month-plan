# Week 19 exam — AWS foundations: accounts, IAM, CLI, S3 and EC2

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 19`

## Multiple-choice questions

### Q1. Which identity should you use for daily AWS work?

- A) An access key in Git
- B) A shared team password
- C) An Identity Center (or IAM) admin with MFA
- D) Root user

### Q2. What is a region?

- A) A VPC
- B) A geographic area with several availability zones
- C) An IAM group
- D) One data center

### Q3. In IAM, if no policy allows an action, the result is:

- A) Ask the user
- B) Allow
- C) Allow for admins only
- D) Deny

### Q4. What gives temporary credentials to a Lambda function?

- A) The root user
- B) An IAM user access key
- C) An IAM role
- D) An S3 bucket policy

### Q5. Under the shared responsibility model, who configures your S3 bucket permissions?

- A) You
- B) The internet provider
- C) Nobody
- D) AWS

### Q6. Why enable S3 versioning?

- A) To make objects public
- B) Faster uploads
- C) To reduce cost
- D) To recover overwritten or deleted objects

### Q7. A stopped EC2 instance:

- A) Is deleted
- B) Is free forever
- C) Costs nothing
- D) Can still cost money for its EBS storage

### Q8. What is the benefit of Session Manager?

- A) Faster CPU
- B) Public IPs
- C) Free instances
- D) Shell access without opening port 22 or managing SSH keys

### Q9. What should you create before building anything in a new account?

- A) Budget alerts
- B) A public bucket
- C) A NAT gateway
- D) A load balancer

### Q10. Least privilege means:

- A) Never use IAM
- B) Use root keys
- C) Grant only the permissions needed for the task
- D) Give admin to everyone

## Hands-on practical

### Account security review

Write `aws-account-review.md` with evidence (CLI output or screenshots) for: root MFA, no root access keys, admin via Identity Center with MFA, 2 budgets, S3 bucket private and versioned, the least-privilege role, no running EC2 instances.

**Steps:**

1. Use `aws iam get-account-summary` (check `AccountMFAEnabled` and `AccountAccessKeysPresent`).
2. Use `aws s3api get-public-access-block` and `get-bucket-versioning`.
3. Use `aws ec2 describe-instances` with a state filter.

**Check:**

```bash
aws iam get-account-summary --query 'SummaryMap.[AccountMFAEnabled,AccountAccessKeysPresent]'
```

**Pass when:** `[1, 0]` (MFA on, no root keys) and all other items have evidence.
