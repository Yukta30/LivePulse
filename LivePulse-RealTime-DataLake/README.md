# LivePulse – Real-Time Data Lake and Device Status Analytics

**Tech**: Scala, Apache Spark (Structured Streaming + Delta Lake), Airflow, Pandas, SQL

A compact demo by Yukta Vajpayee to showcase a Spark + Delta Lake streaming pipeline that tracks device online/offline status in real time. It focuses on a clean, reviewable structure suitable for GitHub — lightweight but realistic enough to demonstrate core ideas (structured streaming, transactionally-consistent data lake, and orchestration with Airflow).

## Features
- Spark Structured Streaming consuming device events from Kafka.
- Delta Lake sink for ACID append/update semantics on device state history.
- Airflow DAG to orchestrate periodic Spark job submissions and run small data-quality checks with Pandas/SQL.
- Docker Compose to bring up Kafka, Postgres, Airflow, and a Spark service for local demos.
- Personal touch: repo copy credits you (Yukta Vajpayee) in README and DAG owner metadata.

## Quickstart (dev/demo)
```bash
unzip LivePulse-RealTime-DataLake.zip
cd LivePulse-RealTime-DataLake

# start services
docker compose up -d --build

# start the demo producer (in another shell)
docker compose exec spark bash -lc "python /opt/producer/device_producer.py"

# trigger the DAG (from UI or CLI)
# Airflow UI: http://localhost:8080  (airflow/airflow)
docker compose exec airflow bash -lc "airflow dags trigger livepulse_etl"
```

## Notes
- This is a demo scaffold. Running Spark + Delta in Docker locally may require tuning; the provided Dockerfiles are meant to be a helpful starting point.
- The Scala streaming job expects a Kafka topic `device-events` and writes Delta files to `/tmp/delta/livepulse` inside the Spark container.

**Author**: Yukta Vajpayee
**License**: MIT
