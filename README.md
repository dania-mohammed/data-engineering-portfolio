# Telecom Revenue Leakage Detection Platform

This project focuses on a critical business problem for telecom companies: identifying and preventing revenue loss. It showcases the use of Apache NiFi and Apache Kafka for scalable, real-time data integration and processing.

## Objective

Build an ETL pipeline to identify discrepancies between different data sources (e.g., network switch data and billing system data) to detect unbilled services, using Apache NiFi for orchestration and Apache Kafka for real-time data streaming.

## Business Problem

Telecom companies often face revenue leakage due to discrepancies between network activity and billing records. This platform aims to automatically detect such discrepancies, helping prevent financial losses and improve operational efficiency.

## Data Sources

- **Network Switch Logs**: Large datasets of logs from network switches or routers detailing every data packet, call, or SMS that passed through the system. Fields include:
  - `customer_id`
  - `service_type` (e.g., voice, data, SMS)
  - `timestamp`
  - `traffic_volume` (for data) or `duration` (for calls)
- **Billing System Records**: Dataset from the billing system containing:
  - `customer_id`
  - `service_type`
  - `invoice_date`
  - `billed_amount`

## ETL Pipeline Steps (NiFi + Kafka)

1. **Extract**
   - Use NiFi processors to ingest the two large datasets (network logs and billing records) from files, databases, or streaming sources.
   - Publish ingested data to Kafka topics for scalable, decoupled processing.

2. **Transform**
   - **Data Aggregation**: Use NiFi processors (e.g., QueryRecord, Aggregator, ExecuteScript) to aggregate the network switch logs by `customer_id` and `service_type` to calculate total usage for each customer (e.g., total data volume, total call duration).
   - **Joins and Discrepancy Analysis**: Use NiFi's JoinRecord or MergeContent processors to join the aggregated network usage data (from Kafka) with the billing records (from Kafka or direct ingest) on `customer_id` and `service_type` and identify records that exist in one dataset but not the other.
   - **Identify Leakage**: Use NiFi's QueryRecord or ExecuteScript processors to flag records where the `traffic_volume` or `call_duration` in the network logs is significantly higher than the `billed_amount` in the billing records, indicating a potential revenue leak.

3. **Load**
   - Store the flagged records in HDFS or another data store for business users or fraud analysts to investigate.
   - Optionally, publish results to a Kafka topic for downstream consumers.

## Platform Components

- **Apache NiFi**: Data ingestion, transformation, and orchestration.
- **Apache Kafka**: Real-time data streaming and messaging.
- **HDFS (Hadoop Distributed File System)**: Scalable storage for big data.
- **Apache Superset**: Data visualization and dashboarding.
- **Docker**: Containerization and orchestration of all services.

## Architecture Overview

1. **Data Ingestion**: Apache NiFi collects and routes telecom data from various sources and publishes to Kafka topics.
2. **Transformation & Analysis**: NiFi consumes from Kafka, performs ETL steps (aggregation, joining, leakage detection), and writes results to HDFS or Kafka.
3. **Storage**: HDFS stores raw and processed data for further analysis.
4. **Visualization**: Apache Superset connects to processed data for interactive dashboards and reporting.

## Prerequisites

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/)

## Getting Started

1. **Clone the Repository**
   ```sh
   git clone <your-repo-url>
   cd telecom-revenue-leakage
   ```

2. **Configure Environment**
   - Update environment variables and configuration files as needed (e.g., NiFi flows, Kafka topics, Superset DB connection).

3. **Start the Platform (All Services in Docker)**
   ```sh
   docker-compose up -d
   ```
   This command will start all services (NiFi, Kafka, HDFS, Superset) in Docker containers.

4. **Access Services**
   - **NiFi UI**: http://localhost:8080
   - **Kafka UI**: http://localhost:8081
   - **Superset**: http://localhost:8088
   - **HDFS Namenode UI**: http://localhost:9870

5. **Data Flow**
   - Configure NiFi to ingest telecom data, publish to Kafka, perform ETL, and write results to HDFS or Kafka.
   - Superset connects to HDFS (or a query engine like Presto/Trino) for visualization.

## Folder Structure

- `nifi/`         : NiFi flow templates and configuration
- `kafka/`        : Kafka broker and topic setup
- `hdfs/`         : HDFS configuration
- `superset/`     : Superset dashboards and config
- `docker-compose.yml` : Docker Compose file to orchestrate all services

## Customization
- Modify the NiFi flows to suit your data sources and business logic.
- Create custom dashboards in Superset for your KPIs.

## Useful Commands

- Start all services: `docker-compose up -d`
- Stop all services: `docker-compose down`
- View logs: `docker-compose logs -f`

## References
- [Apache NiFi Documentation](https://nifi.apache.org/docs.html)
- [Apache Kafka Documentation](https://kafka.apache.org/documentation/)
- [HDFS Documentation](https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HdfsUserGuide.html)
- [Apache Superset Documentation](https://superset.apache.org/docs/intro)

---

**Note:** All ETL and data processing is handled by Apache NiFi and Apache Kafka. No need for PySpark or a Python virtual environment. Please update configuration details and instructions as you implement each component.
