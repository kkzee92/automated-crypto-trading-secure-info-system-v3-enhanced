"""Stablecoin strategy: peg monitoring.
Educational low-risk alerts.
"""
def generate_signal(features: dict) -> str:
    peg_dev = features.get("peg_deviation", 0.0)
    if abs(peg_dev) > 0.5:
        return "ALERT_DEPEG"  # Or HOLD with alert
    return "HOLD"
