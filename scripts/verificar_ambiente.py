import os
from pyspark.sql import SparkSession

os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-17"

spark = SparkSession.builder.appName("teste").master("local[*]").getOrCreate()

df = spark.createDataFrame([(1, "a"), (2, "b")], ["id", "letra"])
df.show()
print(spark.version)

spark.stop()