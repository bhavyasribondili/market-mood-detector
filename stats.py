import numpy as np


def daily_returns(close_prices):
    return close_prices.pct_change().dropna()


def volatility(returns):
    value = returns.std() * np.sqrt(252)
    return float(value.item())


def total_return(close_prices):
    value = (close_prices.iloc[-1] / close_prices.iloc[0]) - 1
    return float(value.item())


def max_gain_and_drop(returns):
    max_gain = float(returns.max().item())
    max_drop = float(returns.min().item())
    return max_gain, max_drop
