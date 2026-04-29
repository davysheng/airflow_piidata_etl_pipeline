<img width="1610" height="1078" alt="image" src="https://github.com/user-attachments/assets/4c1a006b-8eaa-41a4-8e54-b88bf3462d7e" /># 🚀 End-to-End PII Data ETL Pipeline (Airflow & AWS S3)

---

> **Note**: This is a foundational project developed as part of my Data Engineering portfolio. It showcases my ability to build automated, secure, and cloud-integrated ETL pipelines using industry-standard tools like Airflow and AWS. My focus here is on **Data Security (PII masking)** and **Modular Code Architecture**.

---
> **Role Focus**: Data Engineering / Data Security / Cloud Integration
> **Objective**: Building a robust, automated pipeline to handle sensitive data compliance (PII).


## 📌 Project Overview
This project demonstrates a production-ready ETL pipeline designed to handle sensitive information (PII) using a mock dataset. Orchestrated by **Apache Airflow**, the pipeline automates the entire lifecycle of data: from synthetic generation and SHA-256 masking to secure storage in **AWS S3**.

## 🛠️ Tech Stack
- **Orchestration**: Apache Airflow (Deployed via Docker Compose)
- **Data Processing**: Python (Pandas, Faker, Hashlib)
- **Cloud Storage**: AWS S3 (Integrated via Airflow S3Hook)
- **Security**: SHA-256 Hashing for Data Masking

## 📊 Workflow & Results

### 1. Pipeline Monitoring
The Directed Acyclic Graph (DAG) consists of three modular tasks: **Generate -> Mask -> Upload**. All tasks are configured with retry logic and monitored via the Airflow UI.
![Pipeline Success](images/pipeline-success.png)

### 2. Data Security & Masking
To comply with data privacy standards, sensitive fields such as Emails and Phone Numbers are transformed using the SHA-256 algorithm. This ensures the data is anonymized before leaving the local environment.
- **Raw Mock Data**:
![Raw Data](images/piirawdata.png)
- **Anonymized Output**:
![Encrypted Data](images/encrypteddata.png)

## 💡 Key Engineering Highlights
- **Decoupled Architecture**: Separated business logic (`scripts/`) from orchestration logic (`dags/`) to improve maintainability and testability.
- **Containerized Environment**: Managed a complex Docker-based environment, successfully resolving Python pathing and dependency isolation issues.
- **Cloud Integration**: Configured secure connections between on-premise containers and AWS Cloud using Airflow Connections.

## 🚀 Getting Started
1. Clone the repository and navigate to the root directory.
2. Run `docker-compose up -d` to launch the Airflow environment.
3. Configure `aws_s3_conn` in the Airflow UI with your AWS credentials.
4. Manually trigger the `piidata_etl_pipieline` DAG to execute the flow.
