from src.logger import get_logger
from pyspark.sql.functions import broadcast

logger = get_logger(__name__)


def get_invalid_employee_mappings(
        attendance_df,
        employee_df
):

    invalid_df = (
        attendance_df.join(
            employee_df,
            "employee_id",
            "left_anti"
        )
    )

    logger.info(
        "Invalid Employee Mappings Identified Successfully"
    )

    return invalid_df


def join_employee_details(
        attendance_df,
        employee_df
):

    joined_df = (
        attendance_df.join(
            broadcast(employee_df),
            "employee_id",
            "left"
        )
    )

    logger.info(
        "Broadcast Join Completed Successfully"
    )

    return joined_df


def cache_joined_data(df):

    df.cache()

    logger.info(
        "Joined Data Cached Successfully"
    )

    return df