import pandas as pd
from sklearn.preprocessing import StandardScaler


def fill_missing(df):
    """
    Fill missing values:
    - Numeric columns -> Median
    - Object/String columns -> Mode
    """

    df = df.copy()

    for column in df.columns:

        if pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(df[column].median())

        else:
            if not df[column].mode().empty:
                df[column] = df[column].fillna(df[column].mode()[0])

    return df


def encode_dataframe(df):
    return pd.get_dummies(df, drop_first=True)


def scale_dataframe(df):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(df)
    return scaled, scaler