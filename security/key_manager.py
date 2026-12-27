"""Secure key management — load from environment only. Never hardcode.

Supports validation and least-privilege checks. Zero-trust principle: assume compromise until verified.
"""
import os
from typing import Optional, Tuple
import structlog

log = structlog.get_logger()

class KeyManager:
    def __init__(self):
        self.api_key: Optional[str] = os.getenv("EXCHANGE_API_KEY")
        self.api_secret: Optional[str] = os.getenv("EXCHANGE_API_SECRET")

    def get_credentials(self) -> Tuple[str, str]:
        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API credentials not found in environment. "
                "Set EXCHANGE_API_KEY and EXCHANGE_API_SECRET. "
                "Never commit secrets. Prefer paper mode without keys."
            )
        log.info("Credentials loaded from environment (not logged)")
        return self.api_key, self.api_secret

    def validate_least_privilege(self) -> bool:
        """Placeholder: in production, query exchange for key permissions.
        Must confirm no withdrawal scope. Operator must verify."""
        log.info("Least-privilege validation placeholder — operator must verify no withdrawal permission")
        # Real impl: exchange.fetch_permissions or equivalent; reject if 'withdraw' present
        return True

    def rotate_recommended(self) -> bool:
        """Placeholder for key rotation reminders."""
        return True
