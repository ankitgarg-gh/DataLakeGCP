# Data Lake on GCP with PySpark

from pyspark.sql import SparkSession

def main():
    # Initialize Spark session
    spark = SparkSession.builder \
        .appName("Data Lake on GCP") \
        .getOrCreate()

    # Load data from GCP Storage
    data = spark.read.csv("gs://bucket_name/data.csv", header=True, inferSchema=True)

    # Transform data
    transformed_data = data.withColumnRenamed("old_column", "new_column")

    # Write data back to GCP Storage
    transformed_data.write.csv("gs://bucket_name/transformed_data.csv", header=True)

    # Stop Spark session
    spark.stop()

if __name__ == "__main__":
    main()
