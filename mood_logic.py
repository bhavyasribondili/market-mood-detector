def detect_mood(stats):
    ret = stats["return"]
    vol = stats["volatility"]
    max_drop = stats["max_drop"]

    if max_drop < -0.05:
        return "😱 Panic", "Sharp daily drop detected"

    if ret > 0.05 and vol < 0.2:
        return "😎 Confident", "Steady gains with low volatility"

    if vol > 0.3:
        return "😰 Nervous", "High volatility and unstable movement"

    if abs(ret) < 0.02 and vol < 0.15:
        return "😐 Bored", "Little movement and low volatility"

    return "🤔 Uncertain", "Mixed signals from the market"
