
import pandas as pd

def add_features(df):
    df["MA50"] = df["Close"].rolling(window=50).mean()
    df["MA200"] = df["Close"].rolling(window=200).mean()
    df["Daily Return"] = df["Close"].pct_change()
    df.dropna(inplace=True)
    return df