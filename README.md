# Customer Churn Data Pipeline

An end-to-end ETL pipeline that extracts, validates, transforms, and loads customer churn data into a dimensional data warehouse using Python, SQLite, SQL, and Pandas.

---

## Tech Stack

- Python
- Pandas
- SQLite
- SQL
- Faker

---

## Project Structure

```
Customer-Churn-Data-Pipeline/
│
├── data/
│   └── raw/
├── docs/
├── logs/
├── sql/
├── src/
├── tests/
├── generate_data.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## ETL Workflow

1. Generate customer churn dataset
2. Extract data
3. Validate records
4. Transform data
5. Load dimensional warehouse
6. Store results in SQLite

---

## Warehouse Design

### Dimension Tables

- dim_customer
- dim_contract

### Fact Table

- fact_customer_churn

---

## Skills Demonstrated

- ETL Pipeline Development
- Data Validation
- Data Transformation
- Data Warehousing
- SQL
- SQLite
- Python
- Logging
- Project Organization

---

## Author

Matthew Oke