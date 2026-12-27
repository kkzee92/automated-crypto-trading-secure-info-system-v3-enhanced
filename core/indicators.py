"""Technical indicator computations for multi-factor strategies.
Educational implementations using pandas/numpy. Expand with libraries like ta-lib in production.
"""
import pandas as pd
import numpy as np

def compute_rsi(series: pd.Series, period: int = 14) -> float:
    """Compute latest RSI value."""
    if len(series) < period + 1:
        return 50.0
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))
    return float(rsi.iloc[-1]) if not pd.isna(rsi.iloc[-1]) else 50.0

def compute_atr(df: pd.DataFrame, period: int = 14) -> float:
    """Compute latest ATR."""
    if len(df) < period + 1:
        return float(df["close"].std() or 1.0)
    high_low = df["high"] - df["low"]
    high_close = np.abs(df["high"] - df["close"].shift())
    low_close = np.abs(df["low"] - df["close"].shift())
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    atr = tr.rolling(window=period).mean()
    return float(atr.iloc[-1]) if not pd.isna(atr.iloc[-1]) else 1.0

def compute_features(df: pd.DataFrame) -> dict:
    """Compute multi-factor features for strategies."""
    close = df["close"]
    latest_close = float(close.iloc[-1])
    ma50 = float(close.rolling(50).mean().iloc[-1]) if len(df) >= 50 else latest_close
    ma200 = float(close.rolling(200).mean().iloc[-1]) if len(df) >= 200 else float(close.mean())
    volatility = float(close.pct_change().std() * 100) if len(df) > 1 else 1.0
    rsi = compute_rsi(close)
    atr = compute_atr(df)
    return {
        "close": latest_close,
        "ma50": ma50,
        "ma200": ma200,
        "volatility": volatility,
        "rsi": rsi,
        "atr": atr,
        "btc_trend": "UP" if ma50 > ma200 else "DOWN",  # Simplified; enhance with multi-asset
        "peg_deviation": 0.0,
        "protocol_risk_score": 20,
        "tvl_stable": True,
        "rel_strength": 1.02,
    }
