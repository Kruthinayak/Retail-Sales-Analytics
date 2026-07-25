import pandas as pd
from sqlalchemy import create_engine

# Load the cleaned dataset
df = pd.read_csv("../data/retail_sales_cleaned.csv")

# PostgreSQL connection
from sqlalchemy import create_engine

username = "postgres"
password = "Kruthi@2508"
host = "localhost"
port = "5432"
database = "retail_sales"

engine = create_engine(
    f"postgresql+psycopg2://{username}:{password.replace('@', '%40')}@{host}:{port}/{database}"
)

# Send data to PostgreSQL
df.to_sql(
    "sales",
    engine,
    if_exists="replace",
    index=False
)

print("Data imported successfully!")