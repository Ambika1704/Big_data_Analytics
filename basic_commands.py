from pyspark.sql import SparkSession
from pyspark.sql.functions import lit

# 1. Create Spark Session
spark = SparkSession.builder \
    .appName("Basic PySpark Commands") \
    .getOrCreate()

# 2. Generate Sample Data:
spark.range(5).show()

# 3. Create DataFrame:
data = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
df = spark.createDataFrame(data, ["ID", "Name"])
df.show()

# 4. Display Schema:
df.printSchema()

# 5. Select Column:
df.select("Name").show()

# 6. Filter Data:
df.filter(df.ID > 1).show()

# 7. Count Records:
print(f"Total Count: {df.count()}")

# 8. Add Column:
df.withColumn("Country", lit("India")).show()

# 9. SQL Query:
df.createOrReplaceTempView("people")
spark.sql("SELECT * FROM people WHERE ID = 2").show()
