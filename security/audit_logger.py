"""Structured audit logging for signals, risk decisions, and security events.
No secrets logged. Supports anomaly trail.
"""
import json
from datetime import datetime
import structlog

log = structlog.get_logger()

def log_event(event_type: str, details: dict):
    entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "event": event_type,
        "details": details,
    }
    log.info("audit", **entry)
    # Optional: append to encrypted local file or external SIEM in production
