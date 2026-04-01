
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def predict_price(data):

    df = data.reset_index()

    df["Days"] = np.arange(len(df))

    X = df[["Days"]]
    y = df["Close"]

    model = LinearRegression()
    model.fit(X, y)

    future_day = [[len(df) + 1]]

    predicted_price = model.predict(future_day)

    return predicted_price[0]