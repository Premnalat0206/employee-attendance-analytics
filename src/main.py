from config.config import Config

from src.logger import get_logger

from src.ingestion import (
    create_spark_session,
    read_attendance_data,
    read_employee_data
)

from src.validation import (
    validate_attendance_data
)

from src.transformation import (
    remove_duplicates
)

from src.optimization import (
    get_invalid_employee_mappings,
    join_employee_details
)

from src.aggregation import (
    department_summary,
    attendance_percentage,
    top_employees
)

logger = get_logger(__name__)


def main():

    spark = create_spark_session()

    attendance_df = read_attendance_data(
        spark,
        Config.ATTENDANCE_PATH
    )

    employee_df = read_employee_data(
        spark,
        Config.EMPLOYEE_PATH
    )

    valid_df, invalid_df = (
        validate_attendance_data(
            attendance_df
        )
    )

    valid_df = remove_duplicates(
        valid_df
    )

    invalid_mapping_df = (
        get_invalid_employee_mappings(
            valid_df,
            employee_df
        )
    )

    joined_df = (
        join_employee_details(
            valid_df,
            employee_df
        )
    )

    joined_df.cache()

    department_df = (
        department_summary(joined_df)
    )

    attendance_pct_df = (
        attendance_percentage(joined_df)
    )

    top_employees_df = (
        top_employees(joined_df)
    )

    department_df.write.mode(
        "overwrite"
    ).parquet(
        Config.DEPARTMENT_SUMMARY_PATH
    )

    attendance_pct_df.write.mode(
        "overwrite"
    ).parquet(
        Config.ATTENDANCE_PERCENTAGE_PATH
    )

    top_employees_df.write.mode(
        "overwrite"
    ).parquet(
        Config.TOP_EMPLOYEES_PATH
    )

    invalid_mapping_df.write.mode(
        "overwrite"
    ).parquet(
        Config.INVALID_MAPPINGS_PATH
    )

    logger.info(
        "Pipeline Completed Successfully"
    )


if __name__ == "__main__":
    main()