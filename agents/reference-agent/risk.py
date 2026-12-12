"""Deterministic risk layer: the model proposes, code disposes.

Limits live here (or in limits.yaml), never in a prompt, and the agent can't change them.
"""
import os

KILL_SWITCH_FILE = os.getenv("KILL_SWITCH_FILE", "/tmp/KILL_TRADING")
LIMITS = dict(
    max_risk_pct=0.5,          # % of equity risked per trade
    max_daily_loss_pct=2.0,    # stop trading for the day after this loss
    max_positions=5,
    allowed={"SPY", "QQQ", "AAPL", "MSFT", "NVDA"},
)


def check(signal: dict, equity: float, open_positions: int, pnl_today: float, limits: dict = LIMITS) -> tuple[bool, str, int]:
    """Return (ok, reason, quantity)."""
    if os.path.exists(KILL_SWITCH_FILE):
        return False, "kill switch", 0
    if signal["bias"] == "neutral":
        return False, "neutral", 0
    if signal["symbol"] not in limits["allowed"]:
        return False, "symbol not allowed", 0
    if signal["entry"] is None or signal["stop"] is None:
        return False, "missing entry/stop", 0
    if pnl_today <= -equity * limits["max_daily_loss_pct"] / 100:
        return False, "daily loss limit", 0
    if open_positions >= limits["max_positions"]:
        return False, "too many positions", 0
    if (signal["bias"] == "long" and signal["stop"] >= signal["entry"]) or (signal["bias"] == "short" and signal["stop"] <= signal["entry"]):
        return False, "stop on the wrong side of entry", 0
    risk_per_share = abs(signal["entry"] - signal["stop"])
    qty = int((equity * limits["max_risk_pct"] / 100) // risk_per_share)
    if qty < 1:
        return False, "size < 1", 0
    return True, "ok", qty
