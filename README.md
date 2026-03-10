# End-to-End CDC Data Pipeline

---

## 📌 Overview
This repository serves as a practical implementation of a production-grade Change Data Capture (CDC) architecture.
Designed as a foundational exercise to master modern data engineering workflows, the project simulates an
enterprise-level pipeline by capturing real-time database events, managing streaming infrastructure,
and transforming raw data into analytical models in the cloud.

---

## 🎯 Objectives
* **Architectural Understanding:** To build and deploy a resilient, low-latency data pipeline bridging on-premise databases with cloud-based data lakes.
* **Real-time Processing:** To handle streaming data using industry-standard tools (Debezium, Kafka).
* **Modern Data Modeling:** To implement analytics engineering best practices using dbt and cloud data warehousing (AWS Athena).

---

## 🏗️ Architecture & Data Flow
The pipeline follows a robust extract-load-transform (ELT) pattern:
1.  **Data Generation:** A Python script (`generate_orders.py`) continuously simulates transactional data within a MySQL database.
2.  **CDC Ingestion:** **Debezium** monitors MySQL binlogs, capturing row-level inserts/updates/deletes and pushing them as events to an **Apache Kafka** topic.
3.  **Data Lake Storage:** The **Kafka Connect S3 Sink** (`s3-sink.json`) consumes these events and flushes them into an **AWS S3** bucket in a structured format.
4.  **Data Transformation:** **dbt** (`hust_wap_project`) queries the raw S3 data via **AWS Athena**, parsing nested JSON payloads and materializing clean, query-optimized analytical models (e.g., `silver_orders`).

---

## 📂 Repository Structure
The project is organized to separate infrastructure configuration from data modeling logic:

```text
FIRST_AWS/
├── confluentinc-kafka-connect-s3-10.5.1/ # Kafka Connect S3 plugin
├── dbt-env/                              # Virtual environment for dbt
├── hust_wap_project/                     # Main dbt project directory
│   ├── models/
│   │   ├── marts/
│   │   │   ├── silver_orders.sql         # Fact table transformation logic
│   │   │   └── silver_orders.yml         # Model documentation & tests
│   │   └── staging/
│   │       └── sources.yml               # AWS Athena source definitions
│   ├── dbt_project.yml                   # dbt configuration
│   └── profiles.yml                      # dbt connection to Athena
├── docker-compose.yml                    # Infrastructure setup (Kafka, Zookeeper, MySQL, Connect)
├── Dockerfile                            # Custom image configuration
├── generate_orders.py                    # Python script for mock data generation
├── mysql-connector.json                  # Debezium MySQL source configuration
└── s3-sink.json                          # Kafka Connect S3 sink configuration
```

---

## 🚧 Challenges & Technical Resolutions
Building this pipeline from scratch involved overcoming several real-world infrastructure hurdles:

* **Kafka & Debezium Configuration:** Faced significant challenges in configuring the `mysql-connector.json`, specifically handling the MySQL `binlog` permissions and ensuring the Debezium connector could authenticate correctly within the Docker network.
* **Plugin Management:** Resolved issues where Kafka Connect failed to recognize the S3 Sink plugin by meticulously structuring the `Dockerfile` and mounting the correct volume paths for the Confluent S3 connector.
* **dbt-Athena Integration:** Navigated through complex setup errors with the `dbt-athena` adapter, specifically managing the `profiles.yml` configurations and AWS IAM permissions to ensure dbt could successfully materialize tables in the S3 Data Lake.
* **Resource Optimization:** Managed memory constraints on a local machine (7.7GB RAM) while running a full stack of Kafka, Kafka Connect, and MySQL simultaneously via Docker Compose.

---

## 🎯 Conclusion & Future Outlook
This project was a deep dive into the "plumbing" of data engineering. Beyond the successful data flow, it provided invaluable experience in:
* **Troubleshooting Distributed Systems:** Learning to read logs and debug connectivity issues between containerized services.
* **End-to-End Ownership:** Understanding how a single change in the source schema ripples through the entire pipeline.

Going forward, I am committed to practicing and applying these architectural patterns more extensively to **large-scale data systems and real-time financial analytics**, focusing on high availability and automated orchestration.

---

## 🚀 Future Enhancements

* Integrate Apache Airflow to orchestrate dbt runs and Python scripts.

* Implement data quality testing frameworks (e.g., Great Expectations) within the pipeline.

* Set up a CI/CD pipeline using GitHub Actions for automated dbt testing and deployment.

---
