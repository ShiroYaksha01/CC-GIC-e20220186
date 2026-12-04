# Midterm Practical Exam — Variant 12 (Allow-List Network ACLs and an Incident IP Block)

- **Student name:** TEK CHANSETHA
- **Student ID:** e20220186
- **Learner Lab user name:** voclabs/user5623404=TEK_CHANSETHA
- **Blocked public IP:** 203.144.86.198/32
- **Date completed:** 04/12/2026

## 1. Custom VPC
![fw-vpc subnets and route table](images/01-fw-vpc-subnets.png)

## 2. Allow-List NACLs
![fw-web-nacl rules](images/02-fw-web-nacl-rules.png)
![fw-app-nacl rules](images/03-fw-app-nacl-rules.png)

## 3. Acceptance Tests
![Internet 8080 blocked despite fw-app-sg](images/04-app-8080-blocked.png)
![Web to app and software updates](images/05-web-to-app-and-updates.png)
![Web tier through the browser](images/06-browser-web-tier.png)

## 4. Incident Block
![DENY rule for my /32](images/07-block-my-ip-rule.png)
![Browser blocked, CloudShell allowed](images/08-blocked-vs-cloudshell.png)

## 5. README Question
**Why no Security Group could do it (1–3 sentences):**
Security Groups can only allow traffic, not deny it. With a Network ACL, we can block a specific IP using a DENY rule before the ALLOW rule, so everyone else can still access the website.

## Clean-Up Confirmation
- [x] `fw-web`, `fw-app`, `fw-web-sg`, `fw-app-sg`, `fw-igw`, and `fw-vpc` (with both NACLs) deleted.