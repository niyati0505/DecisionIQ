import pandas as pd


def missing_values(df):
    """
    Returns missing values count and percentage.
    """
    missing = df.isnull().sum()
    percent = (missing / len(df)) * 100

    result = pd.DataFrame({
        "Missing Values": missing,
        "Percentage": percent.round(2)
    })

    return result[result["Missing Values"] > 0].sort_values(
        by="Missing Values",
        ascending=False
    )


def duplicate_rows(df):
    """
    Returns duplicate row count.
    """
    return df.duplicated().sum()


def summary_statistics(df):
    """
    Returns descriptive statistics for numerical columns.
    """
    return df.describe().T


def categorical_summary(df):
    """
    Returns summary for categorical columns.
    """
    return df.describe(include=["object"]).T


def top_n(df, column, n=10):
    """
    Returns top N rows based on a column.
    """
    return df.nlargest(n, column)


def bottom_n(df, column, n=10):
    """
    Returns bottom N rows based on a column.
    """
    return df.nsmallest(n, column)


def unique_values(df):
    """
    Returns number of unique values in each column.
    """
    return df.nunique().sort_values(ascending=False)


def null_percentage(df):
    """
    Returns percentage of null values in each column.
    """
    return ((df.isnull().sum() / len(df)) * 100).round(2)


def dataframe_info(df):
    """
    Returns basic dataset information.
    """
    return {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Memory Usage (MB)": round(df.memory_usage(deep=True).sum() / (1024 ** 2), 2)
    }


def numeric_columns(df):
    """
    Returns numeric columns.
    """
    return df.select_dtypes(include=["number"]).columns.tolist()


def categorical_columns(df):
    """
    Returns categorical columns.
    """
    return df.select_dtypes(include=["object"]).columns.tolist()


def datetime_columns(df):
    """
    Returns datetime columns.
    """
    return df.select_dtypes(include=["datetime64"]).columns.tolist()


def correlation_matrix(df):
    """
    Returns correlation matrix of numeric columns.
    """
    return df.select_dtypes(include=["number"]).corr()


def value_counts(df, column, normalize=False):
    """
    Returns value counts for a column.
    """
    return df[column].value_counts(normalize=normalize)