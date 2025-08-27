from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
import os, time, subprocess, pandas as pd, glob

default_args = {
    'owner': 'Yukta Vajpayee',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(seconds=30),
}

with DAG(
    dag_id='livepulse_etl',
    start_date=datetime(2025,1,1),
    schedule_interval=timedelta(minutes=5),
    catchup=False,
    default_args=default_args,
    max_active_runs=1
) as dag:

    submit_spark = BashOperator(
        task_id='submit_spark_job',
        bash_command='bash -lc "cd /opt && /opt/submit.sh"'
    )

    def simple_check(**context):
        # simple data quality: count files in delta folder (parquet for demo)
        files = glob.glob('/tmp/delta/livepulse/*.parquet')
        count = len(files)
        print(f'Found {count} parquet files (device events partitions)')
        # small pandas summary (if any files)
        if count>0:
            df = pd.read_parquet(files[0])
            print('Sample rows:\n', df.head().to_dict(orient='records')[:5])

    dq = PythonOperator(
        task_id='data_quality_check',
        python_callable=simple_check,
        provide_context=True
    )

    submit_spark >> dq
