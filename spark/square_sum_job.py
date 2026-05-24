from pyspark import SparkConf
from pyspark.sql import SparkSession, DataFrame
import pyspark.sql.functions as F
from numpy.random import randint


conf = SparkConf().setAppName("My PySpark App").setMaster("spark://spark-master:7077")
spark = SparkSession.builder.config(conf=conf).getOrCreate()

sample = randint(0, 10_000, size=42).reshape(-1, 1)
df: DataFrame = spark.createDataFrame(data=sample, schema=["value"])

df = df.withColumn("squared_value", F.pow(F.col("value"), 2))
result = df.agg(F.sum("squared_value")).collect()[0][0]
print(result)

spark.stop()
