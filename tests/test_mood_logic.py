import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from mood_logic import detect_mood
def test_confident_mood():
    stats = {
        "return": 0.10,        # +10% return
        "volatility": 0.15,    # low volatility
        "max_gain": 0.03,
        "max_drop": -0.02,
    }

    mood, reason = detect_mood(stats)

    assert mood == "😎 Confident"
def test_panic_mood():
    stats = {
        "return": -0.12,       # big loss
        "volatility": 0.45,
        "max_gain": 0.04,
        "max_drop": -0.08,     # sharp drop
    }

    mood, reason = detect_mood(stats)

    assert mood == "😱 Panic"
