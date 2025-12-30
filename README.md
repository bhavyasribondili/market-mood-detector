Market Mood Detector
What it does:
Market Mood Detector is a small Python project that analyzes recent stock market data and translates price movements into a human-readable “market mood” such as Confident, Nervous, or Panic.

Instead of only showing numbers, the project focuses on interpreting market behavior in a way that is easy to understand.

How it works:
Fetches real historical stock price data from Yahoo Finance using the yfinance library

Analyzes the last 30 days of data to calculate:

Total return

Volatility

Maximum daily gain

Maximum daily drop

Applies simple, explainable rules to determine the market mood

Displays a clear summary in the terminal

Example Output
📊 Market Mood Report — TSLA

Mood: 😰 Nervous
Reason: High volatility and unstable movement

Key Stats:
• 30-day Return: 6.86%
• Volatility: 0.40
• Max Daily Gain: 4.08%
• Max Daily Drop: -4.62%

How to run
1. Clone the repository
git clone <git clone https://github.com/bondilibhavyasri/market-mood-detector.git
cd market-mood-detector
>

2. Install dependencies
pip install -r requirements.txt

3. Run the program
python market_mood.py TSLA


Replace TSLA with any valid stock ticker (e.g. AAPL, MSFT, INFY).

Tests

The project includes simple unit tests for the core mood-detection logic.

Run tests with:

pytest

Why I built it this way

I wanted to go beyond basic charts or comparisons and focus on interpreting data

The mood-based approach makes financial data more intuitive and human-readable

The logic is intentionally simple and explainable rather than complex or opaque

The code is modular so it can easily be extended later.
What I’d improve with more time

Support for multiple stocks or a portfolio view

Configurable time ranges (1 week, 3 months, 1 year)

A small web dashboard (Streamlit or FastAPI)

Smarter mood detection using historical baselines or ML models

Export results as JSON or CSV