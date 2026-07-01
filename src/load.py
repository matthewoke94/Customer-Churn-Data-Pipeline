import pandas as pd
import sqlite3

from config import DATABASE_NAME, SCHEMA_FILE
from logger import logger


def load_data(df):

    logger.info("Loading data into warehouse...")

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    with open(SCHEMA_FILE, "r") as f:
        cursor.executescript(f.read())

    # -----------------------------
    # Customer Dimension
    # -----------------------------
    customer_dim = df[
        [
            "customer_id",
            "customer_name",
            "gender",
            "age"
        ]
    ]

    customer_dim.to_sql(
        "dim_customer",
        conn,
        if_exists="append",
        index=False
    )

    # -----------------------------
    # Contract Dimension
    # -----------------------------
    contract_dim = (
        df[
            [
                "contract",
                "internet_service",
                "payment_method"
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    contract_dim.to_sql(
        "dim_contract",
        conn,
        if_exists="append",
        index=False
    )

    logger.info("Dimension tables loaded successfully.")

    # -----------------------------
    # Fact Table
    # -----------------------------
    contract_lookup = pd.read_sql(
        "SELECT * FROM dim_contract",
        conn
    )

    fact = df.merge(
        contract_lookup,
        on=[
            "contract",
            "internet_service",
            "payment_method"
        ]
    )

    fact = fact[
        [
            "customer_id",
            "contract_id",
            "tenure",
            "monthly_charges",
            "total_charges",
            "churn"
        ]
    ]

    fact.to_sql(
        "fact_customer_churn",
        conn,
        if_exists="append",
        index=False
    )

    logger.info("Fact table loaded successfully.")

    conn.commit()

    conn.close()

    logger.info("Warehouse loaded successfully.")