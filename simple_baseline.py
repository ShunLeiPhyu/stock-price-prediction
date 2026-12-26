"""Test the simplest forecast: tomorrow's closing price = today's closing price.

Run stock_price_prediction.ipynb first. It creates tableau_master.xlsx.
"""
import pandas as pd

df = pd.read_excel("tableau_master.xlsx", parse_dates=["Date"])
df = df.sort_values(["Ticker", "Date"])
df["Next_close"] = df.groupby("Ticker")["Close"].shift(-1)

# Same test period as the models: 2025
test = df[(df["Date"] > "2024-12-31") & df["Next_close"].notna()].copy()
test["Error"] = (test["Next_close"] - test["Close"]).abs()

print(f"Test rows: {len(test):,}")
print(f"Average error (MAE): ${test['Error'].mean():.3f}")
print(f"Average error (MAPE): {(test['Error'] / test['Next_close']).mean():.2%}")
print(test.groupby("Ticker")["Error"].mean().round(3))
