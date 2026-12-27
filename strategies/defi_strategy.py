"""DeFi strategy: protocol health scoring.
Educational high-risk with strict gates.
"""
def generate_signal(features: dict) -> str:
    risk_score = features.get("protocol_risk_score", 50)
    tvl_stable = features.get("tvl_stable", False)

    if risk_score < 30 and tvl_stable:
        return "LONG"  # Small size only
    return "HOLD"
