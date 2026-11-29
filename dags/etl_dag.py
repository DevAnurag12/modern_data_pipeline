from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 9, 30),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    'cost_of_living_pipeline',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    run_etl = BashOperator(
        task_id='run_mock_transform_script',
        bash_command='python /opt/airflow/dags/mock_transform.py'
    )