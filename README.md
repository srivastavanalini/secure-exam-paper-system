# 🎓 Secure Exam Paper Distribution System (AWS)

## 📌 Overview
This project ensures secure distribution of exam papers using AWS cloud services. 
Exam files are stored privately in S3 and accessed using time-limited URLs.

---

## 🚀 Architecture

Student → API Gateway → Lambda → S3 → Temporary Link

---

## 🛠 Technologies Used

- AWS S3 (Storage)
- AWS Lambda (Serverless Compute)
- IAM (Security & Access Control)
- API Gateway (Endpoint)
- EventBridge (Automation)

---

## 🔐 Features

- Private S3 storage (no public access)
- Pre-signed URL generation
- Time-limited access (auto-expiry)
- Serverless architecture
- Scheduled exam release

---

## ⚙️ How It Works

1. Exam paper is uploaded to S3 (private)
2. Lambda generates a temporary secure link
3. API Gateway exposes endpoint to students
4. EventBridge triggers release at exam time
5. Link expires automatically after defined time

---

## 📦 Lambda Function

The Lambda function generates a pre-signed URL:

```python
url = s3.generate_presigned_url(
    'get_object',
    Params={'Bucket': bucket_name, 'Key': object_key},
    ExpiresIn=3600
)
