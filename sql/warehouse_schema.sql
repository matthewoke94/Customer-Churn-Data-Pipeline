DROP TABLE IF EXISTS fact_customer_churn;
DROP TABLE IF EXISTS dim_contract;
DROP TABLE IF EXISTS dim_customer;

CREATE TABLE dim_customer (

    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    gender TEXT,
    age INTEGER

);

CREATE TABLE dim_contract (

    contract_id INTEGER PRIMARY KEY AUTOINCREMENT,
    contract TEXT,
    internet_service TEXT,
    payment_method TEXT

);

CREATE TABLE fact_customer_churn (

    customer_id INTEGER,
    contract_id INTEGER,
    tenure INTEGER,
    monthly_charges REAL,
    total_charges REAL,
    churn TEXT,

    FOREIGN KEY(customer_id)
        REFERENCES dim_customer(customer_id),

    FOREIGN KEY(contract_id)
        REFERENCES dim_contract(contract_id)

);