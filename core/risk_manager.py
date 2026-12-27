"""Independent risk management layer — completely separate from strategy logic.

Enforces position limits, daily loss gates, max drawdown, and kill switch.
Configurable via environment variables. Zero-trust override capability.
"""
from typing import Dict
import os
import structlog

log = structlog.get_logger()

class RiskManager:
    def __init__(self):
        self.max_daily_loss_pct = float(os.getenv("MAX_DAILY_LOSS_PCT", "5.0"))
        self.max_position_pct = float(os.getenv("MAX_POSITION_PCT", "10.0"))
        self.max_drawdown_pct = float(os.getenv("MAX_DRAWDOWN_PCT", "15.0"))
        self.kill_switch = False
        self.daily_pnl = 0.0

    def check_order(self, symbol: str, size: float, capital: float, current_pnl: float) -> bool:
        """Return True if order is allowed under risk rules."""
        if self.kill_switch:
            log.warning("Order blocked: kill switch active")
            return False
        if capital <= 0:
            log.warning("Order blocked: invalid capital")
            return False
        if current_pnl < -(self.max_daily_loss_pct / 100.0) * capital:
            self.kill_switch = True
            log.error("Kill switch activated: daily loss limit exceeded")
            return False
        if abs(size) > (self.max_position_pct / 100.0) * capital:
            log.warning("Order blocked: position size limit exceeded", size=size, limit=self.max_position_pct)
            return False
        if abs(current_pnl) > (self.max_drawdown_pct / 100.0) * capital:
            self.kill_switch = True
            log.error("Kill switch activated: max drawdown exceeded")
            return False
        return True

    def activate_kill_switch(self):
        self.kill_switch = True
        log.critical("Manual kill switch activated")

    def status(self) -> Dict:
        return {
            "kill_switch": self.kill_switch,
            "max_daily_loss_pct": self.max_daily_loss_pct,
            "max_position_pct": self.max_position_pct,
            "max_drawdown_pct": self.max_drawdown_pct,
        }
