import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# 1. Initialize the Glue/Spark Context
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

# 2. Source: Read the Raw CSV from the Data Catalog
# This connects to the table the Crawler found
datasource0 = glueContext.create_dynamic_frame.from_catalog(
    database = "shopsmart_db",
    table_name = "raw_zone",
    transformation_ctx = "datasource0"
)

# 3. Transform: Change Data Types (Schema Enforcement)
# We convert price to double and order_id to long (bigint)
transform1 = ApplyMapping.apply(
    frame = datasource0,
    mappings = [
        ("order_id", "string", "order_id", "long"),
        ("product_name", "string", "product_name", "string"),
        ("price", "string", "price", "double"),
        ("city", "string", "city", "string"),
        ("date", "string", "date", "string")
    ],
    transformation_ctx = "transform1"
)

# 4. Target: Write to S3 in Parquet Format
# "glueparquet" is the optimized writer for AWS
datasink2 = glueContext.write_dynamic_frame.from_options(
    frame = transform1,
    connection_type = "s3",
    connection_options = {"path": "s3://shopsmart-pipeline-imran/clean_zone/"},
    format = "glueparquet",
    transformation_ctx = "datasink2"
)

job.commit()