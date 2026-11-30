# Cloud Lab 3 Submission — AWS Storage Options
- **Student name:** TEK Chansetha
- **Student ID:** e20220186
- **Learner Lab user name:** voclabs/user5623404=TEK_CHANSETHA
- **Date completed:** 30/11/2026

---

## Part 2.1 — Amazon S3

### Bucket list

![S3 bucket list](images/01-s3-bucket-list.png)

### Uploaded files

![Objects in the bucket](images/02-s3-objects.png)

### Static website

![Static website in the browser](images/03-s3-website.png)

---

## Part 2.2 — Amazon EBS

### Volumes page

![Backup Volume in use](images/04-ebs-volumes.png)

### Attached volume (`lsblk`)

![lsblk output](images/05-ebs-lsblk.png)

Which device name did your volume get (`xvdf`, `nvme1n1`, ...)?

### File read on instance-2

![testfile.txt on instance-2](images/06-ebs-second-instance.png)

---

## Part 2.3 — Amazon EFS

### File system and mount targets

![clab-efs and its mount targets](images/07-efs-file-system.png)

### File created on instance-1

![Writing the file on instance-1](images/08-efs-write.png)

### File listed on instance-3

![Reading the file on instance-3](images/09-efs-read.png)

---

## Questions

1. After you turned on static website hosting, the endpoint first answered **403 Forbidden**. Why, and what changed after you added the bucket policy?
   - The bucket did not allow public access to its objects. Disabling Block Public Access alone was insufficient. Adding a bucket policy granting everyone s3:GetObject permission allowed the website files to be accessed publicly.

2. `testfile.txt` was still there after you moved **Backup Volume** to `instance-2`. What would have happened to a file saved on `instance-1`'s **root** volume after terminating `instance-1`?
   - The file would normally be deleted because the root EBS volume is configured to be deleted when the instance terminates. The separate Backup Volume retained testfile.txt because its lifecycle was independent of `instance-1`.

3. Why did you run `mkfs` on `instance-1` but not on `instance-2`?
   - The new EBS volume required formatting to create an ext4 file system. When it was attached to instance-2, the file system already existed. Running `mkfs` again would overwrite the existing file system and could destroy the stored data.

4. Why could `instance-1` and `instance-3` use the EFS file system at the same time, when an EBS volume had to be detached first? Why did they have to be in the subnets of the mount targets?
   - EFS provides shared network file storage through NFS, so multiple instances can access it simultaneously. The EBS volume in this exercise uses a single-instance attachment and must be detached before moving it. The instances were placed in Availability Zones with EFS mount targets to provide network access to the shared file system. Being in the exact same subnet is not a general EFS requirement, although this lab uses that configuration.

5. For each need, choose S3, EBS or EFS and give one reason: (a) a website's images, (b) the disk of a database server, (c) a folder shared by several web servers.
    - Website images -> S3: Object storage is suitable for storing and serving static files.
    - Database server disk -> EBS: Block storage provides persistent storage and suitable disk performance for databases
    - Shared web server folder -> EFS: Multiple servers can access the same files concurrently.


## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] Instances `instance-1`, `instance-2`, `instance-3` terminated.
- [x] `clab-efs` and **Backup Volume** deleted.
- [x] Security groups `efs-sg` and `ec2instances-sg` deleted.
- [x] S3 bucket emptied and deleted.