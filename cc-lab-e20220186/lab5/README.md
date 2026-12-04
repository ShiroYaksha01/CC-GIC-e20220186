# Cloud Lab 5 Submission — AWS Database Lab

- **Student name:** TEK Chansetha
- **Student ID:** e20220186
- **Learner Lab user name:** voclabs/user5623404=TEK_CHANSETHA
- **Date completed:** 01/12/2026

---

## 1. Security Group Rules

`aws-database-options-security-group` with its inbound rules (SSH port 22, Custom TCP ports 8000 and 5173) and its outbound rule.

![Security group rules](images/01-security-group.png)

## 2. EC2 Instance Running

`aws-database-options-lab-instance` in the **Running** state with `aws-database-options-security-group` attached.

![EC2 instance running](images/02-ec2-running.png)

## 3. S3 Bucket

Your `clab-imagestore-…` bucket with its public access settings and bucket policy visible.

![S3 bucket permissions](images/03-s3-bucket.png)

## 4. RDS DB Instance

`aws-dbo-sql` with the status **Available** and its endpoint visible.

![RDS DB instance](images/04-rds-sql.png)

## 5. Aurora DB Status

The `aws-dbo-aurora` cluster with the status **Available** and its writer and reader endpoints visible.

![Aurora DB status](images/05-aurora-cluster.png)

## 6. DynamoDB Table

The `posts` table with the status **Active** and its partition key `post_id` visible.

![DynamoDB table](images/06-dynamodb-table.png)

## 7. Application Configuration and Testing

The EC2 instance terminal after `npm start`, showing that the application started.

![Application started in the terminal](images/07-app-start.png)

The application running in your browser at `http://<Public_IP_of_EC2>:5173`, with the address bar visible.

![Application in the browser](images/08-app-browser.png)

## 8. Final Infrastructure

One collage of the resources you created: EC2 instance, security group, RDS and Aurora databases, DynamoDB table and S3 bucket.

![Final infrastructure](images/09-final-infrastructure.png)

## 9. Signup and Sample Post

The signup or login page and a sample post you created.

![Signup and sample post](images/10-signup-post.png)

## Errors and troubleshooting (optional)

Screenshots of any error messages you met, and what you did about them.

---

## Questions

1. Signup writes to the Aurora **writer** endpoint and login reads from the **reader** endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?
    - Since the Aurora cluster has no Aurora Replica, the reader endpoint connects to the writer instance. The application still works because the writer instance supports both read and write operations, allowing users to sign up and log in successfully using the same database instance.

2. A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?
    - The `user_post` table in RDS stores the post ID and username, while the `posts` table in DynamoDB stores the post ID, title, content, and optional media URL. The `/get_posts` endpoint retrieves data from RDS and uses the matching post ID to fetch details from DynamoDB, combining them into a complete post returned to the frontend.

3. The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?
    - Both posts will have the same ID because the time format `%H:%M:%S` does not include the date or milliseconds. This causes a duplicate primary key error in RDS, preventing the second post from being created. Using a UUID or a full timestamp with microseconds would help prevent this issue.

4. Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?
    - Post content is stored in DynamoDB because different posts may contain different fields, such as optional media attachments. DynamoDB provides a flexible schema, allowing posts with varying structures to be stored without requiring every post to have the same fields, unlike a traditional SQL table.

5. The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.
    - Storing passwords in plain text risks exposing users' actual passwords if the database is compromised. Allowing public read access to the S3 bucket risks exposing private or sensitive media files to unauthorized users.


## Clean up

- [x] EC2 instance terminated and `aws-database-options-security-group` deleted.
- [x] RDS instance `aws-dbo-sql` and Aurora cluster `aws-dbo-aurora` deleted.
- [x] S3 bucket emptied and deleted.
- [x] DynamoDB table `posts` deleted.