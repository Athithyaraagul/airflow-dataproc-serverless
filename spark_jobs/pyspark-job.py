import sys
from pyspark.sql import SparkSession

input_path = sys.argv[1]

spark = SparkSession.builder.appName("athi-airflow-dag-spark").getOrCreate()

df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(input_path)
)

df.show(5)
df.printSchema()

spark.stop()