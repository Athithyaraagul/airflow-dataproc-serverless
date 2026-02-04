# Dataproc Serverless with Airflow (Cloud Composer)

This repository demonstrates how to orchestrate a **Dataproc Serverless PySpark job**
using **Apache Airflow** running on **Google Cloud Composer**.

The pipeline reads a CSV file from **Google Cloud Storage (GCS)** and executes a
PySpark job on Dataproc Serverless without managing clusters.

---

## Architecture

Airflow (Cloud Composer)  
→ Dataproc Serverless (Batch)  
→ PySpark Job  
→ Google Cloud Storage  

---

## Repository Structure

```
airflow-dataproc-serverless/
├── dags/
│   └── dataproc_serverless_pyspark_people_csv.py
├── spark_jobs/
│   └── pyspark_job.py
├── requirements.txt
└── README.md
```

---

## Prerequisites

- Google Cloud Project
- Cloud Composer 3 environment
- Dataproc Serverless API enabled
- Google Cloud Storage bucket for data and Spark jobs
- IAM roles:
  - Dataproc Worker
  - Dataproc Admin
  - Service Account User
  - Storage Object Admin

---

## GCS Layout

```
gs://<your-bucket>/
├── input/
│   └── people.csv
├── jobs/
│   └── pyspark_job.py
└── output/
```

---

## Deployment Steps

### 1. Upload PySpark Job

Upload the PySpark script to GCS:

```
gs://<your-bucket>/jobs/pyspark_job.py
```

### 2. Upload DAG to Composer

Upload the DAG file to the **Composer DAGs bucket** (not your data bucket):

```
dags/dataproc_serverless_pyspark_people_csv.py
```

### 3. Trigger the DAG

- Open Airflow UI from Cloud Composer
- Enable the DAG
- Trigger it manually

---

## Important Notes

- Composer environment buckets and data buckets **must be separate**
- Dataproc Serverless batch IDs must be:
  - lowercase
  - hyphen-separated
  - max 63 characters
- Dataproc batches are immutable; clear failed runs before retrying

---

## Troubleshooting

Common issues:
- **Batch ID validation error** → fix batch_id format
- **Permission denied** → add Dataproc Worker role
- **File not found** → verify GCS paths and filenames
- **Batch already exists** → clear task and trigger a new run

---

## Status

This project has been tested successfully on:
- Cloud Composer 3
- Airflow 2.10+
- Dataproc Serverless (asia-south1)
