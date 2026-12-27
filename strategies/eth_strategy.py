"""ETH strategy: BTC-aligned with beta adjustment and RSI filter.
Educational placeholder.
"""
def generate_signal(features: dict) -> str:
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    ma200 = features.get("ma200", close)
    rsi = features.get("rsi", 50)
    btc_trend = features.get("btc_trend", "UP")

    if btc_trend != "UP":
        return "HOLD"

    if ma50 > ma200 and close > ma50 and rsi < 75:
        return "LONG"
    elif ma50 < ma200 and close < ma50 and rsi > 25:
        return "SHORT"
    return "HOLD"
