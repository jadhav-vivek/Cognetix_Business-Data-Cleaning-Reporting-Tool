import pandas as pd

def clean_data(df):
    df = df.drop_duplicates()
    df = df.fillna(method='ffill')
    for col in df.select_dtypes(include=['float64','int64']).columns:
        df = df[df[col] >= 0]
    return df