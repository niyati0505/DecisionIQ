import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from db_connection import engine

query = """
SELECT *
FROM public.vw_sales_details;
"""

df = pd.read_sql(query, engine)

print("=" * 70)
print("           DECISIONIQ - DATA QUALITY REPORT")
print("=" * 70)

print("\n1. Missing Values")
print(df.isnull().sum())

print("\n2. Duplicate Rows")
print(df.duplicated().sum())

print("\n3. Null Percentage")

null_percent = (df.isnull().sum() / len(df) * 100).round(2)
print(null_percent)

print("\n4. Summary Statistics")
print(df.describe(include="all"))