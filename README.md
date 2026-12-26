# Stock Price Prediction

Can machine learning predict tomorrow's stock price? This project tests five models on Apple, Microsoft, NVIDIA, Tesla and Amazon, using daily data from 2018 to 2025.

**Short answer: not better than a simple guess.** The best model was about as accurate as assuming tomorrow's price will be the same as today's.

**Tools:** Python (pandas, scikit-learn, XGBoost, TensorFlow), SQL (SQLite), Tableau, Amazon Chronos

## Dashboard

![Four charts for Apple: closing price, return by Fear and Greed level, RSI, and MACD signal](images/dashboard.png)

The original dashboard was built in Tableau. This picture was redrawn in Python from the same data.

- RSI and MACD alone say very little about whether the price will go up or down the next day.
- Returns were lowest on "Fear" days, but there were only 15 of them, so this is not strong evidence.

## Results

All models were tested on 2025 data they had not been trained on. The error is the average difference between the predicted and real price.

| Method | Average error |
|---|---|
| XGBoost, predicting returns (best model) | $4.73 |
| **Simple guess: same price as today** | **$4.73** |
| LSTM, predicting returns* | $4.74 |
| Random Forest, predicting returns | $4.76 |
| SVR, predicting returns | $4.80 |
| Amazon Chronos (pretrained model) | $5.06 |
| Random Forest, predicting prices (after tuning) | $11.24 |
| LSTM, predicting prices (before tuning) | $35.69 |

*The LSTM needs 30 days of history first, so it was tested on fewer days. The simple guess scores $4.67 on those days.

## What we learned

1. **Compare with a simple guess first.** The models beat Amazon Chronos, which looked like a success, but they did not beat the simple guess.
2. **What you predict matters more than the model.** Predicting the daily return instead of the price cut Random Forest's error from $11.24 to $4.76.
3. **More data columns did not help.** Adding technical and market mood indicators made every price model worse.
4. **A high R² can be misleading.** Several weak price models still scored above 0.9, because tomorrow's price is usually close to today's.

![Average error and R² for the first round of price models](images/model-comparison.png)

![Apple: real price compared with the best and worst models in 2025](images/forecast-apple.png)

The best model's line follows the real price closely, but mostly because it stays near the previous day's price.

## How it works

1. **Collect:** download prices, the VIX and the S&P 500 from Yahoo Finance.
2. **Store:** build a SQLite database with four tables and combine them with SQL (`JOIN`, `LAG`, `CASE WHEN`, `GROUP BY`, rolling averages).
3. **Explore:** check outliers, correlations and trends.
4. **Model:** train on 2018 to 2023, validate on 2024 and test on 2025.
5. **Improve:** tune the models, then predict returns instead of prices.

## Run it yourself

1. Run `pip install -r requirements.txt`.
2. Open `stock_price_prediction.ipynb` and run the cells from top to bottom. It downloads the data for you.
3. Run `python simple_baseline.py` to check the simple guess.

Results can change slightly between runs, because Yahoo Finance updates its data and some models use randomness.

## Limitations

- The project predicts only one day ahead, for five large US companies.
- It does not include news, earnings or trading costs.
- This is a learning project, not financial advice.

## My role

This was a three-person group project for a Data Analytics Case Study course (2026).

I proposed the project idea and worked with my teammates on every stage: data collection and cleaning, SQL, charts, the Tableau dashboard, modeling, the report and the presentation.
