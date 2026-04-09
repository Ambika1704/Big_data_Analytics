from pyspark.sql import SparkSession
from pyspark.sql.functions import to_date, year, month, dayofmonth, datediff, col
from pyspark.ml.feature import StringIndexer, OneHotEncoder, VectorAssembler
from pyspark.ml import Pipeline

# 1. Initialize Spark Session
spark = SparkSession.builder \
    .appName("Sales Analysis") \
    .getOrCreate()

# 2. Load Dataset:
df = spark.read.csv("data/train.csv", header=True, inferSchema=True, escape='"')
df.show(5)
df.printSchema()

# 3. Data Cleaning:
# Drop columns: "Row ID", "Postal Code"
df = df.drop("Row ID", "Postal Code")

# Remove duplicates:
df = df.dropDuplicates()
df.show(5)

# 4. Handle Missing Values:
from pyspark.sql.functions import count, when, col
df.select([count(when(col(c).isNull(), c)).alias(c) for c in df.columns]).show()

# Replace numerical columns with 0
df = df.fillna(0)

# Replace categorical columns with "Unknown"
df = df.fillna("Unknown")

# 5. Data Transformation:
# Convert "Order Date" and "Ship Date" to date format using to_date()
df = df.withColumn("Order Date", to_date(col("Order Date"), "dd/MM/yyyy"))
df = df.withColumn("Ship Date", to_date(col("Ship Date"), "dd/MM/yyyy"))
df.select("Order Date", "Ship Date").show(5)

# 6. Feature Engineering:
# Extract year, month, day from Order Date
df = df.withColumn("Year", year(col("Order Date")))
df = df.withColumn("Month", month(col("Order Date")))
df = df.withColumn("Day", dayofmonth(col("Order Date")))

# Create "shipping_days" column (Ship Date - Order Date)
df = df.withColumn("shipping_days", datediff(col("Ship Date"), col("Order Date")))
df.select("Year", "Month", "Day", "shipping_days").show(5)

# 7. Convert Sales Column:
# Convert "Sales" column to numeric (double)
df = df.withColumn("Sales", col("Sales").cast("double"))

# 8. Data Analysis:
df.groupBy("Category").sum("Sales").show()

# 9. Encoding:
# Apply StringIndexer on: Ship Mode, Segment, Region, Category, Sub-Category
cat_cols = ["Ship Mode", "Segment", "Region", "Category", "Sub-Category"]

indexers = [
    StringIndexer(inputCol=c, outputCol=c + "_Index", handleInvalid="keep")
    for c in cat_cols
]

# Apply OneHotEncoder
encoder = OneHotEncoder(
    inputCols=[c + "_Index" for c in cat_cols],
    outputCols=[c + "_OHE" for c in cat_cols]
)

# 10. Feature Assembly:
# Use VectorAssembler
# Combine all features into a column named "features"
numeric_cols = ["Year", "Month", "Day", "shipping_days"]
assembler_inputs = [c + "_OHE" for c in cat_cols] + numeric_cols

assembler = VectorAssembler(
    inputCols=assembler_inputs, 
    outputCol="features",
    handleInvalid="skip"
)

# 11. Pipeline Creation:
# Create pipeline using indexers + encoder + assembler
pipeline = Pipeline(stages=indexers + [encoder, assembler])

# Fit model
model = pipeline.fit(df)

# Transform dataset
df_final = model.transform(df)
df_final.select("features").show(5)

# 12. Final Output:
df_final.select("features", "Sales").show(5)
df_final.printSchema()

spark.stop()
