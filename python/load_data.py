import pandas as pd
from db_connection import engine

query = """
SELECT *
FROM public.vw_sales_details;
"""

df = pd.read_sql(query, engine)

print("\nFirst 5 Rows")
print(df.head())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())