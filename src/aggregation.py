from src.logger import get_logger
from pyspark.sql.functions import (
    count,
    avg,
    sum,
    round
)
from pyspark.sql.window import Window
from pyspark.sql.functions import dense_rank

logger = get_logger(__name__)


def department_summary(df):

    result_df = (
        df.groupBy("department")
          .agg(
              count("attendance_id").alias("total_attendance"),
              round(
                  avg("work_hours"), 2
              ).alias("avg_hours")
          )
    )

    logger.info(
        "Department Summary Generated Successfully"
    )

    return result_df


def attendance_percentage(
        df,
        total_working_days=2
):

    result_df = (
        df.groupBy(
            "employee_id",
            "employee_name"
        )
        .agg(
            count("attendance_date")
            .alias("days_present")
        )
    )

    result_df = result_df.withColumn(
        "attendance_pct",
        (
            result_df.days_present
            / total_working_days
        ) * 100
    )

    logger.info(
        "Attendance Percentage Generated Successfully"
    )

    return result_df


def top_employees(df):

    employee_hours_df = (
        df.groupBy(
            "employee_id",
            "employee_name",
            "department"
        )
        .agg(
            sum("work_hours")
            .alias("total_hours")
        )
    )

    rank_window = (
        Window.partitionBy("department")
              .orderBy(
                  employee_hours_df.total_hours.desc()
              )
    )

    result_df = (
        employee_hours_df.withColumn(
            "department_rank",
            dense_rank().over(rank_window)
        )
    )

    logger.info(
        "Top Employees Generated Successfully"
    )

    return result_df