from config import RAW_DATA_PATH
from logger import logger
from extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_data
import traceback

logger.info("===================================")
logger.info("Customer Churn ETL Pipeline")
logger.info("===================================")

try:
    # Extract
    df = extract_data(RAW_DATA_PATH)

    # Validate
    df = validate_data(df)

    # Transform
    df = transform_data(df)

    # Load
    load_data(df)

    logger.info("ETL Pipeline completed successfully.")

except Exception as e:
    logger.error(f"Pipeline failed: {e}")
    traceback.print_exc()