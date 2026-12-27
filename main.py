#!/usr/bin/env python3
"""
Enhanced Automated Crypto Trading Information System v3
Educational framework — Paper trading recommended by default.
Supports multiple asset classes with independent risk gates and real indicators.
"""
import os
import argparse
from dotenv import load_dotenv
import structlog
import pandas as pd

from data_collectors.market_data import fetch_ohlcv_df
from core.indicators import compute_features
from strategies.btc_strategy import generate_signal as btc_signal
from strategies.eth_strategy import generate_signal as eth_signal
from strategies.altcoin_strategy import generate_signal as alt_signal
from strategies.stablecoin_strategy import generate_signal as stable_signal
from strategies.defi_strategy import generate_signal as defi_signal
from core.risk_manager import RiskManager
from security.audit_logger import log_event
from security.key_manager import KeyManager

load_dotenv()
log = structlog.get_logger()

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v3 (Paper Mode)")
    parser.add_argument("--paper", action="store_true", default=True, help="Run in paper trading mode")
    parser.add_argument("--asset", type=str, default="BTC", help="Asset class: BTC, ETH, ALT, STABLE, DEFI")
    parser.add_argument("--symbol", type=str, default="BTC/USDT", help="CCXT symbol")
    parser.add_argument("--exchange", type=str, default="binance", help="CCXT exchange id")
    args = parser.parse_args()

    log.info("Starting system", mode="paper", asset=args.asset, symbol=args.symbol)
    log_event("system_start", {"asset": args.asset, "paper": True, "version": "v3-enhanced"})

    print("WARNING: Educational software only. Not financial advice. Trade at your own risk.")
    print(f"Paper mode | Asset class: {args.asset} | Symbol: {args.symbol}\n")

    try:
        km = KeyManager()
        if os.getenv("EXCHANGE_API_KEY"):
            km.validate_least_privilege()
    except Exception as e:
        log.warning("Key check skipped or failed (expected in pure paper mode)", error=str(e))

    try:
        df = fetch_ohlcv_df(args.exchange, args.symbol, timeframe="1h", limit=200)
        if df is None or df.empty:
            print("No market data retrieved.")
            return

        features = compute_features(df)

        risk_mgr = RiskManager()
        capital = 10000.0  # Paper capital example

        asset = args.asset.upper()
        if asset in ("BTC", "BITCOIN"):
            signal = btc_signal(features)
        elif asset in ("ETH", "ETHEREUM"):
            signal = eth_signal(features)
        elif asset in ("ALT", "ALTCOIN"):
            signal = alt_signal(features)
        elif asset in ("STABLE", "STABLECOIN"):
            signal = stable_signal(features)
        elif asset in ("DEFI",):
            signal = defi_signal(features)
        else:
            signal = "HOLD"

        size = 0.0
        allowed = False
        if signal in ("LONG", "SHORT") and risk_mgr.check_order(args.symbol, capital * 0.05, capital, 0.0):
            size = capital * 0.05 / max(features.get("volatility", 1.0), 0.5)
            # ATR-based refinement
            atr = features.get("atr", 1)
            size = min(size, capital * 0.02 / max(atr / features["close"], 0.01))
            allowed = True

        log_event("signal_generated", {"signal": signal, "size": size, "asset": args.asset, "allowed": allowed, "rsi": features.get("rsi")})
        print(f"Signal: {signal}")
        print(f"Suggested paper size (risk-adjusted): {size:.2f} (of {capital} paper capital)")
        print(f"Features: RSI={features.get('rsi', 0):.1f}, ATR={features.get('atr', 0):.2f}, Vol={features.get('volatility', 0):.2f}%")
        print(f"Risk gates: {risk_mgr.status()}")
        print("Kill switch ready. All operations paper-only by default.")
        print("\nSee strategies/ and security/ for full modular components.")

    except Exception as e:
        log.error("Runtime error", error=str(e))
        print(f"Error (safe fallback): {e}")

if __name__ == "__main__":
    main()
