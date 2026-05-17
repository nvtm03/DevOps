from airflow import DAG
from airflow.decorators import task
from datetime import datetime
import random


with DAG(
    dag_id='my_dag',
    start_date=datetime(2026, 5, 1),
    schedule_interval=None,
    catchup=False
) as dag:
    
    @task
    def make_sample():
        return random.sample(range(10_000), 42)
    

    @task
    def squaring_sample(sample):
        return [x ** 2 for x in sample]
    
    @task
    def sum_squared_sample(squared_sample):
        return sum(squared_sample)
    
    sample = make_sample()
    squared_sample = squaring_sample(sample)
    result = sum_squared_sample(squared_sample)
