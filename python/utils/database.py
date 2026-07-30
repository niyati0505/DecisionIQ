import pandas as pd

from db_connection import engine


def load_view(view_name):
    """
    Load any PostgreSQL view into a pandas DataFrame.
    """

    query = f"""
    SELECT *
    FROM {view_name};
    """

    df = pd.read_sql(query, engine)

    return df