# Trading Strategies by Asset Class (Enhanced v3)

All logic is educational and must be rigorously backtested with realistic fees, slippage, funding rates, and regime changes before any consideration of live use. Risk manager always overrides.

## BTC (Bitcoin)
- **Approach**: Trend-following (dual moving averages 50/200, RSI momentum filter 30-70, ATR volatility gate)
- **Timeframes**: Daily / 4H primary; 1H for entry refinement
- **Sizing**: Volatility-adjusted (ATR-based), moderate allocation (example 3-7% of risk capital base)
- **Filters**: Volume confirmation (> average), multi-timeframe alignment, volatility ceiling (skip if > threshold), no extreme funding
- **Risk**: Medium. High liquidity reduces slippage. Use as market benchmark.

## ETH (Ethereum)
- **Approach**: Similar to BTC with beta adjustment (typically 1.2-1.5x), BTC-trend alignment filter, RSI filter
- **Sizing**: Equal or 80-90% of BTC depending on regime and correlation
- **Notes**: Higher beta; can amplify moves. Prefer long only when BTC trend is supportive. Monitor L2 activity.

## Altcoins (Top 20-50 by liquidity)
- **Approach**: BTC-led filter (only trade in BTC uptrend) + relative strength vs BTC or ETH + RSI momentum
- **Sizing**: 20-40% of equivalent BTC size; further reduced for lower liquidity
- **Additional filters**: Minimum daily volume (e.g., $5M+), order book depth, avoid low-cap or thin books, check for upcoming unlocks/events
- **Risk**: High. Liquidity, correlation breakdown, and idiosyncratic risks (hacks, delistings).

## Stablecoins
- **Approach**: Peg monitoring (deviation alerts >0.5%), selective yield opportunities only on high-quality, audited venues with proven track records
- **Risk**: Low but not zero (depeg events, smart contract risk)
- **Actions**: Alerts on deviation, review protocols continuously, hard exit on depeg or negative news

## DeFi
- **Approach**: Protocol health scoring (TVL stability, multiple audits, APY vs independent risk score, governance activity)
- **Risk**: High (smart contract, impermanent loss, governance attacks, oracle manipulation)
- **Gates**: Only established protocols (top TVL, >1 year history), continuous on-chain monitoring, hard exit on risk-score rise, anomalous activity, or exploit reports. Small position sizes.

## General Rules Across All
- Independent risk manager overrides all signals (position size, daily loss %, max drawdown, kill switch)
- Paper trade extensively (months) before any live consideration
- Never use withdrawal-enabled keys
- Position sizes decrease with volatility, lower liquidity, and higher correlation risk
- Continuous monitoring, anomaly detection, and circuit breakers recommended
- Log all decisions for post-analysis

See individual `strategies/*.py` files for code sketches and extensible signal generators. Indicators computed in `core/indicators.py`.
