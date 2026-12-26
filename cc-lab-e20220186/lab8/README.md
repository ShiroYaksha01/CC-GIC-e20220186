# Cloud Lab 8 Submission — Cost Estimation

Copy this template to `cc-lab-YOUR_ID/lab8/README.md` in your own repository. Follow [the instructions](lab8-instruction.md). Put your screenshots in `lab8/images/` and your CSV export in `lab8/estimate.csv`.

- **Student name:** TEK Chansetha
- **Student ID:** e20220186
- **Date completed:** 26/12/2026
- **Public estimate link:** https://calculator.aws/#/estimate?id=d77da8ae7b7752281a79c0c341cad651fd2d6a39
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.28 |
| Amazon RDS for MySQL | 263.17 | 3,158.04 |
| **Total** | **346.83** | **4,161.96** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. Which service costs the most in your estimate? Give one reason from its configuration.
   - Amazon RDS for MySQL is the most expensive service in mu estimation. It is because of Multi-AZ deployment, which maintains a standby database in another Availability Zone to provide high availability and automatic failover, increasing the overall cost.

2. Change the RDS deployment from **Multi-AZ** to **Single-AZ** (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?
    - Changing the Amazon RDS deployment from Multi-AZ to Single-AZ reduced the monthly cost from $263.17 to $140.71, saving $122.46 per month (46.53%). However, Single-AZ loses the standby database in another Availability Zone and automatic failover, resulting in lower availability and a higher risk of downtime during database failures or maintenance.

3. The EC2 workload uses **Daily spike traffic** (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?
    - Daily spike traffic is cheaper because only one EC2 instance runs during normal traffic, while the second instance runs only during peak hours. With On-Demand pricing, you pay for the time each instance runs, reducing unnecessary costs during periods of low traffic.

4. Why is it useful to estimate the cost of an architecture **before** deploying it?
    - Estimating the cost of an architecture before deploying it helps plan the budget, identify expensive services, and compare different configurations. It also helps optimize resource usage and avoid unexpected AWS bills.


## AI note (optional)

An AI tool suggested correcting my EC2 outbound data transfer from 500 GB to 200 GB per month. I verified this by reviewing the lab instructions and updating the AWS Pricing Calculator. The estimated monthly EC2 cost decreased from $59.19 to $32.19.