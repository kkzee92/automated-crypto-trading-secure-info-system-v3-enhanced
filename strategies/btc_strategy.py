"""BTC strategy: dual MA trend + RSI momentum filter + ATR volatility gate.
Educational multi-factor implementation.
"""
def generate_signal(features: dict) -> str:
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    ma200 = features.get("ma200", close)
    rsi = features.get("rsi", 50)
    atr = features.get("atr", 1)
    vol = features.get("volatility", 1)

    # Volatility ceiling filter
    if vol > 8.0 or atr > close * 0.05:  # Skip extreme volatility
        return "HOLD"

    if ma50 > ma200 and close > ma50 and 30 < rsi < 70:
        return "LONG"
    elif ma50 < ma200 and close < ma50 and 30 < rsi < 70:
        return "SHORT"
    return "HOLD"
