from src.ml.price_predictor import predict_price
from src.data.fetch_data import get_stock_data
from src.features.features import add_features

import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.title("AI Stock Market Prediction Dashboard")

stock = st.selectbox(
    "Select Indian Stock",
    ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ITC.NS"]
)

start = "2023-01-01"
end = "2025-01-01"

data = yf.download(stock, start=start, end=end)

st.write("Stock Data", data.tail())

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=data.index,
    y=data["Close"],
    mode="lines",
    name="Close Price"
))

st.plotly_chart(fig)

st.write("Latest Price:", data["Close"].iloc[-1])
predicted_price = predict_price(data)

st.subheader("AI Prediction")

st.write("Predicted Next Price:", predicted_price)

last_pred = float(predicted_price[-1])
last_actual = float(data["Close"].iloc[-1])

# show result in streamlit UI
if last_pred > last_actual:
    st.success("Stock price is predicted to increase 📈")
else:
    st.error("Stock price is predicted to decrease 📉")
#st.title("AI Stock Dashboard")

st.title("AI Stock Prediction Dashboard")

ticker = st.text_input("Enter Stock Symbol", "AAPL")

data = get_stock_data(ticker)
data = add_features(data)

st.write(data.tail())

st.line_chart(data["Close"])