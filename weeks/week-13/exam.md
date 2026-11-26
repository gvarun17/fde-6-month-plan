# Week 13 exam — AWS foundations: accounts, IAM, CLI, S3 and EC2

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 13`

## Multiple-choice questions

### Q1. Which identity should you use for daily AWS work?

- A) Root user
- B) A shared team password
- C) An Identity Center (or IAM) admin with MFA
- D) An access key in Git

### Q2. What is a region?

- A) A VPC
- B) A geographic area with several availability zones
- C) One data center
- D) An IAM group

### Q3. In IAM, if no policy allows an action, the result is:

- A) Allow
- B) Allow for admins only
- C) Deny
- D) Ask the user

### Q4. What gives temporary credentials to a Lambda function?

- A) The root user
- B) An IAM user access key
- C) An IAM role
- D) An S3 bucket policy

### Q5. Under the shared responsibility model, who configures your S3 bucket permissions?

- A) AWS
- B) Nobody
- C) The internet provider
- D) You

### Q6. Why enable S3 versioning?

- A) To recover overwritten or deleted objects
- B) Faster uploads
- C) To make objects public
- D) To reduce cost

### Q7. A stopped EC2 instance:

- A) Costs nothing
- B) Is free forever
- C) Is deleted
- D) Can still cost money for its EBS storage

### Q8. What is the benefit of Session Manager?

- A) Shell access without opening port 22 or managing SSH keys
- B) Faster CPU
- C) Free instances
- D) Public IPs

### Q9. What should you create before building anything in a new account?

- A) A NAT gateway
- B) A load balancer
- C) Budget alerts
- D) A public bucket

### Q10. Least privilege means:

- A) Give admin to everyone
- B) Use root keys
- C) Never use IAM
- D) Grant only the permissions needed for the task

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
