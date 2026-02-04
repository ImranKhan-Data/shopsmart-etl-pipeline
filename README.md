# ShopSmart: Serverless Retail ETL Pipeline

**An end-to-end Data Engineering pipeline on AWS that transforms messy retail logs into an optimized Data Lake for analytics.**

## Project Overview
In the retail industry, sales data often arrives in unstructured or "messy" formats—containing duplicates, null values, and inefficient file types such as CSV. This project automates the cleaning and ingestion process using a fully serverless architecture.

The objective of this project is to ingest raw, error-prone sales data and convert it into a partitioned, high-performance Parquet Data Lake without managing infrastructure.

## Architecture
The pipeline follows a Multi-Hop (Bronze to Silver) architecture to ensure data quality and lineage.

![Data Lake Architecture](assets/s3-data-lake-zones.png)

### Architectural Components

| Stage | Service | Function |
| :--- | :--- | :--- |
| **Ingestion** | **Amazon S3** (Raw Zone) | Stores the raw, immutable CSV logs exactly as they arrive from the source. |
| **Cataloging** | **AWS Glue Crawler** | Automatically scans the raw data to infer schema and data types. |
| **Processing** | **AWS Glue (Spark)** | A Serverless Spark job that cleans data, enforces schema validation, and converts CSV to Parquet. |
| **Storage** | **Amazon S3** (Clean Zone) | Stores the optimized, Snappy-compressed Parquet files ready for analysis. |
| **Analytics** | **Amazon Athena** | Enables SQL-based analysis of the transformed data in the Clean Zone. |

## Technical Implementation

### 1. Ingestion (Data Simulation)
A Python script (`scripts/generate_data.py`) was developed to simulate a legacy cash register system. This script generates realistic data quality issues, including:
* Duplicate transactions
* Null values (e.g., missing city fields)
* Inconsistent date formats

### 2. Transformation (ETL)
An AWS Glue Visual ETL job manages the processing logic at scale.
* **Source:** S3 Raw Zone (CSV)
* **Transformation:** Schema enforcement (casting `price` to Double, `date` to String) and partition management.
* **Target:** S3 Clean Zone (Parquet format with Snappy compression).

![Glue ETL Job Configuration](assets/glue-job-success.png)

### 3. Analytics
Final queries are executed in Amazon Athena against the optimized Parquet files. This approach reduces query costs and improves performance significantly compared to querying raw CSV files.

![Athena Query Results](assets/athena-query-results.png)

## Repository Structure

```text
shopsmart-etl-pipeline/
│
├── assets/                     # Project screenshots and diagrams
│   ├── s3-data-lake-zones.png
│   ├── glue-job-success.png
│   └── athena-query-results.png
│
├── scripts/                    # Source code and utilities
│   ├── generate_data.py        # Python script to generate sample data
│   └── etl_job.py              # The AWS Glue ETL Logic
│
└── README.md                   # Project documentation
```
### Setup and Usage
### 1. Data Generation
Run the generation script locally to create the dataset:
```bash

python scripts/generate_data.py

Bash
python scripts/generate_data.py
```

## 2. Upload Data
Upload the generated messy_sales_data.csv to your S3 Raw Zone: s3://[your-bucket-name]/raw_zone/

## 3. Deploy Infrastructure
Create an IAM Role with AmazonS3FullAccess and AWSGlueServiceRole.

Configure an AWS Glue Crawler to index the raw_zone.

Create an AWS Glue ETL Job to process data from Raw to Clean zones.

## 4. Run Pipeline
Trigger the ETL job to process the data. Once complete, run a second crawler on the clean_zone to update the Data Catalog.

## 5. Analyze
```
Execute SQL queries in Amazon Athena:

SQL
SELECT * FROM "clean_zone" LIMIT 10;

