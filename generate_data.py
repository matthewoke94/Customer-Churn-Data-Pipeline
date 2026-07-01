import os
import random
import pandas as pd
from faker import Faker

fake = Faker()

# Create data directory
os.makedirs("data/raw", exist_ok=True)

contracts = ["Month-to-month", "One year", "Two year"]

internet_services = [
    "DSL",
    "Fiber Optic",
    "No"
]

payment_methods = [
    "Electronic Check",
    "Mailed Check",
    "Bank Transfer",
    "Credit Card"
]

rows = []

for customer_id in range(1, 5001):

    tenure = random.randint(1, 72)

    monthly_charges = round(random.uniform(20, 120), 2)

    total_charges = round(tenure * monthly_charges, 2)

    rows.append({
        "customer_id": customer_id,
        "customer_name": fake.name(),
        "gender": random.choice(["Male", "Female"]),
        "age": random.randint(18, 75),
        "tenure": tenure,
        "contract": random.choice(contracts),
        "internet_service": random.choice(internet_services),
        "payment_method": random.choice(payment_methods),
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "churn": random.choice(["Yes", "No"])
    })

df = pd.DataFrame(rows)

df.to_csv("data/raw/customer_churn.csv", index=False)

print("Customer churn dataset generated successfully!")