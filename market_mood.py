import sys
import yfinance as yf
from stats import (
    daily_returns,
    volatility,
    total_return,
    max_gain_and_drop,
)
from mood_logic import detect_mood

def main():
    # Argument handling
    if len(sys.argv) < 2:
        print("Usage: python market_mood.py <STOCK_TICKER>")
        return
    ticker = sys.argv[1].upper()
    print(f"\n📊 Market Mood Report — {ticker}\n")
    # Fetch data
    data = yf.download(ticker, period="1mo", progress=False)
    if data.empty:
        print("❌ Invalid ticker or no data available.")
        return
    close_prices = data["Close"]
    returns = daily_returns(close_prices)

    total_ret = total_return(close_prices)
    vol = volatility(returns)
    max_gain, max_drop = max_gain_and_drop(returns)

    stats = {
        "return": total_ret,
        "volatility": vol,
        "max_gain": max_gain,
        "max_drop": max_drop,
    }
    mood, reason = detect_mood(stats)
    print(f"Mood: {mood}")
    print(f"Reason: {reason}\n")

    print("Key Stats:")
    print(f"• 30-day Return: {stats['return'] * 100:.2f}%")
    print(f"• Volatility: {stats['volatility']:.2f}")
    print(f"• Max Daily Gain: {stats['max_gain'] * 100:.2f}%")
    print(f"• Max Daily Drop: {stats['max_drop'] * 100:.2f}%\n")
if __name__ == "__main__":
    main()
