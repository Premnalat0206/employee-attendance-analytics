from pyspark.sql import SparkSession
from src.logger import get_logger
from config.config import Config
from pyspark.sql.types import *
from src.utils import check_file_exists

logger = get_logger(__name__)

def create_spark_session():
    spark = SparkSession.builder\
                        .appName(Config.APP_NAME)\
                        .getOrCreate()
    
    logger.info("Spark Session Created Successfully ")
    return spark

def get_attendance_schema():
    schema = StructType([
    StructField("attendance_id", StringType(), True),
    StructField("employee_id", StringType(), True),
    StructField("attendance_date", StringType(), True),
    StructField("login_time", StringType(), True),
    StructField("logout_time", StringType(), True),
    StructField("work_hours", DoubleType(), True)
])
    return schema

def get_employee_schema():
    schema = StructType([

        StructField("employee_id", StringType(), True),

        StructField("employee_name", StringType(), True),

        StructField("department", StringType(), True),

        StructField("designation", StringType(), True),

        StructField("city", StringType(), True)

    ])

    return schema

def read_attendance_data(spark,path):

    if not check_file_exists(path,logger):
        raise FileNotFoundError(
            f"file not found : {path}"
        )
    
    schema = get_attendance_schema()

    df = spark.read\
              .format("csv")\
              .option("header",True)\
              .schema(schema)\
              .load(path)
    
    logger.info(f"Attendance Data Read Successfully : {path}")

    return df        


def read_employee_data(spark,path):
    if not check_file_exists(path,logger):
        raise FileNotFoundError(
            f"File Not Found : {path}"
        )
    
    schema = get_employee_schema()

    df = spark.read\
              .format("csv")\
              .option("header",True)\
              .schema(schema)\
              .load(path)
    
    logger.info(f"Employeee Data Read Successfully : {path}")
    
    return df


