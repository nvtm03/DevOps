FROM apache/airflow:2.7.1
WORKDIR /opt/airflow

USER root
RUN apt update && apt -y install procps default-jre

USER airflow

RUN pip3 install apache-airflow-providers-apache-spark==4.1.1 pyspark==3.5.0

COPY ./dags/ ./dags/
COPY ./spark/ ./spark/
