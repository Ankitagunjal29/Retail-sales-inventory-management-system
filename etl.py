import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime

# Read CSV
df = pd.read_csv("datasets/customers.csv")

# Cleaning
df.drop_duplicates(inplace=True)

df['city'] = df['city'].str.title()

df.dropna(inplace=True)

# Connect MySQL
engine = create_engine(
"mysql+mysqlconnector://root:Ankita_%40_123@localhost/retail"
)

# Check existing customer IDs
existing = pd.read_sql(
"SELECT customer_id FROM customer",
engine
)

# Keep only new customers
df = df[
~df['customer_id'].isin(
existing['customer_id']
)
]

# Insert only new data
df.to_sql(
'customer',
engine,
if_exists='append',
index=False
)

log = open("logger.txt","a")

log.write(
f"{datetime.now()} : Data loaded successfully\n"
)

log.close()

print("Data loaded successfully")