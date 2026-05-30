from src.logger  import get_logger
from pyspark.sql.functions import col

logger = get_logger(__name__)

def validate_attendance_data(df):

    invalid_condition = (
                        col("employee_id").isnull() |
                        col("work_hours")  <=  0
    )

    valid_data = df.filter(~invalid_condition)
    invalid_data = df.filter(invalid_condition)
    
    logger.info("Valid and Invalid data seperated successfully")
    logger.info(f"The count of valid data : {valid_data.count()}")
    logger.info(f"The count of invalid data : {invalid_data.count()}")

    return valid_data,invalid_data