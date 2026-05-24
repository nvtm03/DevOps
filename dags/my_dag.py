from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime
from airflow.decorators import task

@task
def after_spark():
    print("Spark job finished successfully")

with DAG(
    dag_id='my_dag',
    start_date=datetime(2026, 5, 1),
    schedule_interval=None,
    catchup=False
) as dag:
    spark_task = SparkSubmitOperator(
        task_id='my_spark_task',
        application='/opt/airflow/spark/square_sum_job.py',
        conn_id='my_spark'
    )

    after_spark_task = after_spark()
    spark_task >> after_spark_task
