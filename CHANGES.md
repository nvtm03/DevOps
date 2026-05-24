# CHANGES

## Added

- Добавлен Spark-кластер в docker-compose: `spark-master` и `spark-worker`.
- Добавлен PySpark-скрипт `spark/square_sum_job.py`.
- Добавлен Airflow provider для Spark: `apache-airflow-providers-apache-spark`.
- Добавлен пакет `pyspark` в кастомный образ Airflow.
- Добавлен DAG `my_dag` с задачей `SparkSubmitOperator` для отправки Spark job.
- Добавлена вторая задача `after_spark` через декоратор `@task`.
- Добавлено подключение Airflow Connection `my_spark` для связи с Spark Master.

## Changed

- Логика DAG изменена: вместо чистого TaskFlow API теперь используется смешанный подход — `SparkSubmitOperator` + `@task`.
- Образ Airflow изменён через `Dockerfile`: добавлена Java и Spark-зависимости.
- Структура проекта расширена: появилась директория `spark/` со Spark-приложением.
- Проект теперь запускает не только Airflow, но и Spark-инфраструктуру через Docker Compose.
