from logger import logger


def validate_data(df):
    """
    Validate customer churn dataset.
    """

    logger.info("Running data validation...")

    # Remove duplicate customers
    df = df.drop_duplicates(subset=["customer_id"])

    # Remove missing values
    df = df.dropna()

    logger.info(f"Validation complete. Records remaining: {len(df)}")

    return df