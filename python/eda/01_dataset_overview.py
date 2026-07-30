import os
import sys

# Add parent directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from db_connection import engine

query = """
SELECT *
FROM public.vw_sales_details;
"""

df = pd.read_sql(query, engine)

print("=" * 70)
print("DATASET OVERVIEW")
print("=" * 70)

print("\nShape of Dataset:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())