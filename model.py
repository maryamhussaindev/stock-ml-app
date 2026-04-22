import os
import time

import yfinance as yf
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

from ta.momentum import RSIIndicator
from ta.trend import MACD


def run_pipeline(symbol):

    os.makedirs("outputs", exist_ok=True)
    
    timestamp = int(time.time())
    tree_filename = f"tree_{timestamp}.png"

    df = yf.download(symbol, period="1y", interval="1d")

    if df.empty:
        return {"error": "No data found for symbol"}

    close = df["Close"].squeeze()

    df["return"] = close.pct_change()
    df["rsi"] = RSIIndicator(close).rsi()
    df["macd"] = MACD(close).macd()
    df["sma_10"] = close.rolling(10).mean()
    df["sma_20"] = close.rolling(20).mean()
    df["volatility"] = df["return"].rolling(5).std()

    df["future"] = close.shift(-5)
    df["target"] = (df["future"] > close).astype(int)

    df = df.dropna()

    features = ["rsi", "macd", "sma_10", "sma_20", "volatility"]

    X = df[features]
    y = df["target"]

    split = int(len(df) * 0.7)

    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    model = DecisionTreeClassifier(
        max_depth=4,
        min_samples_leaf=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    train_pred = model.predict(X_train)
    test_pred = model.predict(X_test)

    results = {
        "symbol": symbol,
        "train_acc": round(accuracy_score(y_train, train_pred), 2),
        "test_acc": round(accuracy_score(y_test, test_pred), 2),
        "train_f1": round(f1_score(y_train, train_pred), 2),
        "test_f1": round(f1_score(y_test, test_pred), 2),
        "precision_train": round(precision_score(y_train, train_pred), 2),
        "precision_test": round(precision_score(y_test, test_pred), 2),
        "recall_train": round(recall_score(y_train, train_pred), 2),
        "recall_test": round(recall_score(y_test, test_pred), 2),
        "features": features
    }

    plt.figure(figsize=(14, 7))

    plot_tree(
        model,
        feature_names=features,
        class_names=["DOWN", "UP"],
        filled=True,
        rounded=True,
        fontsize=8
    )

    plt.title(f"Decision Tree - {symbol}")

    tree_path = f"outputs/{tree_filename}"
    plt.savefig(tree_path, bbox_inches="tight", dpi=150)
    plt.close()

    results["tree"] = tree_filename

    X_latest = X.iloc[[-1]]
    prediction = model.predict(X_latest)[0]
    prediction_label = "UP" if prediction == 1 else "DOWN"
    results["next_week_prediction"] = prediction_label

    return results