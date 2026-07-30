import os


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

CSV_FOLDER = os.path.join(PROJECT_ROOT, "reports", "csv")

EXCEL_FOLDER = os.path.join(PROJECT_ROOT, "reports", "excel")


os.makedirs(CSV_FOLDER, exist_ok=True)
os.makedirs(EXCEL_FOLDER, exist_ok=True)


def export_csv(dataframe, filename):
    """
    Export DataFrame to CSV
    """

    dataframe.to_csv(
        os.path.join(CSV_FOLDER, filename),
        index=True
    )

    print(f"CSV Exported → {filename}")


def export_excel(dataframe, filename):
    """
    Export DataFrame to Excel
    """

    dataframe.to_excel(
        os.path.join(EXCEL_FOLDER, filename),
        index=True
    )

    print(f"Excel Exported → {filename}")