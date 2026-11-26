# Week 19 · Day 5 (Friday) — EC2: launch, connect, terminate

**Goal:** Run a small server, connect without SSH keys, and remove it.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. A t3.micro (or t4g.micro) instance for one hour uses free allowance/credits. A forgotten instance keeps costing money.

## Steps

1. Console → EC2 → Launch instance: name `fde-test`, Amazon Linux 2023, type `t3.micro`, no key pair, a security group with **no inbound rules**.

2. Under Advanced details, choose an IAM instance profile with the managed policy `AmazonSSMManagedInstanceCore` (create the role if needed).

3. After 2–3 minutes, connect with **Session Manager** (Connect → Session Manager). Run `curl -s http://169.254.169.254/latest/meta-data/instance-type` (may need IMDSv2 token) or simply `uname -a` and `df -h`.

4. Terminate the instance (Instance state → Terminate). Check that the EBS volume is deleted too.

## Check that it works

```bash
aws ec2 describe-instances --filters Name=tag:Name,Values=fde-test --query 'Reservations[].Instances[].State.Name' --output text
```

**Expected result:** `terminated`

## Clean-up

- Terminate the instance. Delete the security group you created. Check EC2 → Volumes is empty.

**Done when:** You connected with Session Manager (no open port 22) and the instance is terminated.

[← Back to week 19](../README.md)
