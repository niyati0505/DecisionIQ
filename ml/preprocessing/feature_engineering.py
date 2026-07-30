import pandas as pd


def add_date_features(df, date_column):

    df = df.copy()

    df[date_column] = pd.to_datetime(df[date_column])

    df["year"] = df[date_column].dt.year

    df["month"] = df[date_column].dt.month

    df["quarter"] = df[date_column].dt.quarter

    df["day"] = df[date_column].dt.day

    df["weekday"] = df[date_column].dt.weekday

    return df