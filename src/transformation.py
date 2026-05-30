from src.logger import get_logger

logger = get_logger(__name__)


def remove_duplicates(df):

    before_count = df.count()

    deduplicated_df = df.dropDuplicates(
        ["attendance_id"]
    )

    after_count = deduplicated_df.count()

    duplicates_removed = (
        before_count - after_count
    )

    logger.info(
        f"Duplicate Records Removed: {duplicates_removed}"
    )

    logger.info(
        f"Records Before Deduplication: {before_count}"
    )

    logger.info(
        f"Records After Deduplication: {after_count}"
    )

    return deduplicated_df