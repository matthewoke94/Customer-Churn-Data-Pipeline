from logger import logger


def transform_data(df):
    """
    Transform customer churn data.
    """

    logger.info("Starting data transformation...")

    # Standardize text columns
    df["gender"] = df["gender"].str.title()
    df["contract"] = df["contract"].str.title()
    df["internet_service"] = df["internet_service"].str.title()
    df["payment_method"] = df["payment_method"].str.title()
    df["churn"] = df["churn"].str.title()

    # Remove impossible ages
    df = df[df["age"] >= 18]

    # Remove negative charges
    df = df[df["monthly_charges"] >= 0]
    df = df[df["total_charges"] >= 0]

    logger.info(f"Transformation complete. Remaining records: {len(df)}")

    return df