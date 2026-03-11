from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("orders-transform").getOrCreate()

data = [
    (1, "apple", 5),
    (2, "banana", 10),
    (3, "orange", 8)
]

df = spark.createDataFrame(data, ["id", "product", "quantity"])

df = df.withColumn("quantity_x2", df.quantity * 2)

df.show()

spark.stop()