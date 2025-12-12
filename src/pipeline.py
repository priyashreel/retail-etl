from logger_conf import get_logger
from extract import extract_data
from transform import transform_data
from load import load_to_sql

import os

logger = get_logger("etl_pipeline")

# Path to your raw data file
RAW_DATA = "../data/sales.csv"
REPORT_PATH = "../data/daily_report.csv"
DB_NAME = "../sales.db"   # load_to_sql uses default "sales.db" if not provided; we will use default file in project root

def run_pipeline():
    try:
        logger.info("Starting ETL pipeline")
        df = extract_data(RAW_DATA)

        clean_df, summary = transform_data(df)

        # load cleaned data and summary to SQLite
        load_to_sql(clean_df, "clean_sales", db_name=DB_NAME)
        load_to_sql(summary, "daily_summary", db_name=DB_NAME)

        # save daily summary CSV report
        summary.to_csv(REPORT_PATH, index=False)
        logger.info(f"Daily report saved at: {REPORT_PATH}")

        logger.info("ETL Pipeline completed successfully!")
    except Exception as e:
        logger.exception("ETL pipeline failed")
        raise

if __name__ == "__main__":
    run_pipeline()