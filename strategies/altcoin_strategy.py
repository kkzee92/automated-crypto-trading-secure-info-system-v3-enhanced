"""Altcoin strategy: BTC-led filter + relative strength + RSI.
Educational high-risk sketch.
"""
def generate_signal(features: dict) -> str:
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    rsi = features.get("rsi", 50)
    btc_trend = features.get("btc_trend", "UP")
    rel_strength = features.get("rel_strength", 1.0)

    if btc_trend != "UP" or rel_strength < 1.0:
        return "HOLD"

    if close > ma50 and 40 < rsi < 65:
        return "LONG"
    return "HOLD"
