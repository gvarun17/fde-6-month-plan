# Week 13 — AWS foundations: accounts, IAM, CLI, S3 and EC2

**Phase:** Phase 3 — Cloud and production delivery (weeks 13–17)  
**Dates:** Mon 22 Feb 2027 to Sun 28 Feb 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customers run their systems in a cloud, and AWS is the most common one in US job posts. An FDE must
work safely inside a customer's account: understand identities and permissions, find resources, store data, and
never cause a surprise bill or a security hole. This week you set up your own AWS account the safe way and learn
the core services. It also starts your preparation for the AWS AI Practitioner exam (week 14).

## Learning objectives

At the end of this week, you can:

- Create an AWS account with MFA, a budget alert and a non-root admin user.
- Explain regions, availability zones, IAM users, roles and policies.
- Use the AWS CLI with a named profile.
- Create and secure an S3 bucket (block public access, versioning, encryption).
- Write a least-privilege IAM policy and test it.
- Launch, connect to and terminate an EC2 instance safely.

## Study content

### Regions and the shared responsibility model

AWS has **regions** (for example `us-east-1`) and each region has several **availability zones** (separate data centers).
Choose a region near users and allowed by the customer's data rules. **Shared responsibility:** AWS secures the cloud
(hardware, facilities); you secure what you put in it (identities, data, network rules, patches).

### Account safety first

The **root user** can do everything, including close the account. Turn on **MFA** for root and do not use root for daily work.
Create an admin identity with **IAM Identity Center** (recommended) or an IAM user. Create **AWS Budgets** alerts before you build
anything. On the **Free plan**, AWS does not charge you until you upgrade, but some services may need the Paid plan.

### IAM: users, roles, policies

**IAM** controls who can do what. A **user** is a person or app with long-term credentials. A **role** gives temporary credentials
to whoever assumes it (a Lambda function, a GitHub workflow, a person). A **policy** is JSON that allows or denies **actions** on
**resources**. Default is deny. Follow **least privilege**: allow only the actions and resources a task needs.

### S3

**S3** stores objects (files) in **buckets**. Bucket names are global. Keep **Block Public Access** on. Turn on **versioning** to recover
deleted or overwritten files. Objects are encrypted at rest by default (SSE-S3). Access is controlled by IAM policies and bucket
policies. Use S3 for documents, exports, backups and static files.

### EC2 and CloudShell

**EC2** gives virtual servers (**instances**). You choose an **AMI** (image), an **instance type** (size), a **security group**
(firewall rules) and a **key pair** or **Session Manager** for access. Stopped instances still cost money for storage; terminate them
when done. **CloudShell** is a free browser terminal with the AWS CLI already logged in.

## Diagrams

### Safe account setup

```mermaid
flowchart TD
  A["Create AWS account (Free plan)"] --> B["MFA on root"]
  B --> C["Budget alerts: $1 and $10"]
  C --> D["IAM Identity Center: admin user + MFA"]
  D --> E["AWS CLI: aws configure sso --profile fde"]
  E --> F["Daily work with the fde profile, never root"]
```

### IAM policy evaluation

```mermaid
flowchart TD
  R["Request: s3:GetObject on bucket/kb/returns.md"] --> D1{"Explicit Deny?"}
  D1 -- yes --> X["DENY"]
  D1 -- no --> A1{"Any Allow matches?"}
  A1 -- yes --> Y["ALLOW"]
  A1 -- no --> Z["DENY (default)"]
```

## Resources (free, official docs first)

- [AWS Free Tier](https://aws.amazon.com/free/)
- [AWS: Root user best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html)
- [AWS Budgets: Creating a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-create.html)
- [IAM Identity Center: Getting started](https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.html)
- [AWS CLI v2: Install](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [IAM policy reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html)
- [Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
- [AWS Skill Builder: AI Practitioner exam prep (free)](https://skillbuilder.aws/category/exam-prep/ai-practitioner-AIF-C01)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Create a safe AWS account | [labs/day-1.md](labs/day-1.md) |
| Tuesday | AWS CLI with a named profile | [labs/day-2.md](labs/day-2.md) |
| Wednesday | S3: a secure bucket for the knowledge base | [labs/day-3.md](labs/day-3.md) |
| Thursday | Least-privilege IAM policy | [labs/day-4.md](labs/day-4.md) |
| Friday | EC2: launch, connect, terminate | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 13` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- AIF-C01 exam is on Sunday of week 14. Start the free AWS Skill Builder exam-prep plan this week (about 1 hour per day inside your study time).
- Your credits expire and the Free plan ends after 6 months. Upgrade to the Paid plan only if you need a service that the Free plan blocks, and keep the budgets on.
