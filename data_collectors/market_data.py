"""Public market data collector using CCXT. No authentication required for public endpoints.
"""
import ccxt
import pandas as pd
from typing import Optional
import structlog

log = structlog.get_logger()

def fetch_ohlcv_df(exchange_id: str, symbol: str, timeframe: str = "1h", limit: int = 200) -> Optional[pd.DataFrame]:
    """Fetch OHLCV data and return as DataFrame."""
    try:
        exchange_class = getattr(ccxt, exchange_id)
        exchange = exchange_class({"enableRateLimit": True})
        ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        df.set_index("timestamp", inplace=True)
        log.info("Market data fetched", exchange=exchange_id, symbol=symbol, rows=len(df))
        return df
    except Exception as e:
        log.error("Failed to fetch market data", error=str(e), exchange=exchange_id, symbol=symbol)
        return None
