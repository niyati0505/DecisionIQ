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
print("              DECISIONIQ - SALES ANALYSIS")
print("=" * 70)

# ------------------------------
# Revenue
# ------------------------------

total_revenue = df["payment_value"].sum()
average_order = df["payment_value"].mean()
highest_order = df["payment_value"].max()
lowest_order = df["payment_value"].min()

print(f"\nTotal Revenue        : {total_revenue:,.2f}")
print(f"Average Order Value  : {average_order:.2f}")
print(f"Highest Order Value  : {highest_order:.2f}")
print(f"Lowest Order Value   : {lowest_order:.2f}")

# ------------------------------
# Payment Method Distribution
# ------------------------------

print("\nPayment Method Distribution\n")

print(df["payment_type"].value_counts())

# ------------------------------
# Revenue by State
# ------------------------------

print("\nTop 10 States by Revenue\n")

state_sales = (
    df.groupby("customer_state")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

print(state_sales.head(10))