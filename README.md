# Лабораторная работа: Airflow + Spark

Этот проект демонстрирует запуск PySpark-скрипта из Apache Airflow через `SparkSubmitOperator` с использованием Docker-окружения.

## Цель работы

Цель лабораторной работы — настроить Airflow и Spark в контейнерной среде, подготовить Spark-приложение на PySpark и запускать его из DAG Airflow.

## Состав проекта

Структура проекта включает:

- `dags/` — DAG-файлы Airflow;
- `spark/` — PySpark-скрипты;
- `Dockerfile` — кастомизация образа Airflow: установка Java, `pyspark` и `apache-airflow-providers-apache-spark`;
- `docker-compose.yml` — описание контейнеров Airflow и Spark и параметров их запуска.

## Используемые технологии

- Apache Airflow 2.7.1;
- Apache Spark 3.5.0;
- PySpark;
- Docker и Docker Compose.

## Реализованный Spark-скрипт

PySpark-скрипт генерирует набор случайных чисел, создаёт DataFrame с колонкой `value`, добавляет колонку `squared_value` как квадрат значения, затем считает сумму по `squared_value` и выводит результат.

## Реализованный DAG

Создан DAG `my_dag` с ручным запуском через `schedule_interval=None` и отключённым `catchup=False`.

DAG содержит две задачи:

- `my_spark_task` — запуск Spark-скрипта через `SparkSubmitOperator`;
- `after_spark` — Python-задача через декоратор `@task`, которая выполняется после успешного завершения Spark-задачи

## Запуск проекта

```bash
docker compose up -d --build
```

## Ожидаемый результат

После ручного запуска DAG Airflow отправляет PySpark-скрипт в Spark-кластер через `SparkSubmitOperator`, Spark выполняет приложение, а после успешного завершения запускается следующая задача в DAG.

### Где смотреть результаты

- Интерфейс Airflow: `http://localhost:8080`
- Spark Master UI: `http://localhost:4040`
- Spark Worker UI: `http://localhost:8081`

## Результаты работы

1. Успешный запуск DAG `my_dag` в Airflow

   ![](imgs/image1.png)

   ![](imgs/image2.png)

2. Удачное выполнение Spark-приложения

   ![](imgs/image3.png)
   ![](imgs/image4.png)
