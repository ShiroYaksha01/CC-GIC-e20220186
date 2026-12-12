# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name:**
- **Student ID:**
- **Learner Lab user name:**
- **Bucket name:**
- **Date completed:**

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.
    - I click Upload and the browser sends the file to Amazon S3, which stores it as an object in my bucket (a PUT request).
    - S3 sees the PUT event and, because of the trigger I added, sends an event notification to AWS Lambda.
    - Lambda starts educative-lambda-function with the event JSON. It runs with the permissions of IAM's LabRole.
    - The function reads the bucket name and object key from the event, works out the file extension, and calls S3 to copy the object into <type>/<filename> and delete the original.
    - The function lists the bucket, counts the files in each folder, and calls print.
    - Lambda sends the printed output to Amazon CloudWatch Logs, which stores it in the log group for the function. I read it as a log event in the newest log stream.

2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?
   - The function writes into the same bucket that triggers it. An upload is a PUT event, while the function's copy_object is a Copy event. With the trigger limited to PUT, the function's own copy does not start it again. With All object create events, the copy would start the function a second time. The key would now be png/file.png, so the function would try to copy the object onto itself. S3 refuses that, the function fails, and Lambda retries it. If the code wrote a new key each time instead, it would loop forever and cost money.

3. The function uses `LabRole`. Which two permissions does this role need for the function to work?
   - S3 access to the bucket: read the object (s3:GetObject), write the copy (s3:PutObject), delete the original (s3:DeleteObject) and list the bucket (s3:ListBucket).
   - CloudWatch Logs access: create the log group and stream and write events (logs:CreateLogGroup, logs:CreateLogStream, logs:PutLogEvents). Without this, print output would never appear.

4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?
   - AWS runs the code on servers it manages. Lambda starts an execution environment when the trigger fires and stops it when the function finishes, so I never touch a server. I pay only for the number of invocations and the compute time used (duration multiplied by the configured memory). Nothing is charged while the function is idle. There are also small costs for S3 storage and CloudWatch log storage.


## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.