"""Data and execution tools. Execution is PAPER unless ALLOW_LIVE=1 is set *and* a human confirms."""
import os

PAPER = os.getenv("ALLOW_LIVE") != "1"


def daily_bars_csv(symbol: str, days: int = 180) -> str:
    """Daily OHLCV as compact CSV (free data via yfinance; swap for Alpaca data or an MCP tool)."""
    import yfinance as yf
    df = yf.download(symbol, period="1y", interval="1d", auto_adjust=True, progress=False)
    df.columns = [c[0].lower() if isinstance(c, tuple) else c.lower() for c in df.columns]
    return df[["open", "high", "low", "close", "volume"]].round(2).tail(days).to_csv()


def broker():
    from alpaca.trading.client import TradingClient
    return TradingClient(os.environ["ALPACA_API_KEY"], os.environ["ALPACA_SECRET_KEY"], paper=PAPER)


def account_state(client) -> tuple[float, int, float]:
    """(equity, open positions, today's P&L)."""
    acct = client.get_account()
    equity = float(acct.equity)
    return equity, len(client.get_all_positions()), equity - float(acct.last_equity)


def submit_bracket(client, signal: dict, qty: int):
    """Limit entry with an attached stop (OTO). Asks a human first, every time."""
    from alpaca.trading.enums import OrderClass, OrderSide, TimeInForce
    from alpaca.trading.requests import LimitOrderRequest, StopLossRequest
    mode = "PAPER" if PAPER else "LIVE"
    prompt = f"[{mode}] Approve {signal['bias']} {qty} {signal['symbol']} @ {signal['entry']} stop {signal['stop']}? [y/N] "
    if input(prompt).strip().lower() != "y":
        return None
    if not PAPER and input("LIVE account. Type LIVE to confirm: ") != "LIVE":
        return None
    side = OrderSide.BUY if signal["bias"] == "long" else OrderSide.SELL
    return client.submit_order(LimitOrderRequest(
        symbol=signal["symbol"], qty=qty, side=side, limit_price=signal["entry"], time_in_force=TimeInForce.DAY,
        order_class=OrderClass.OTO, stop_loss=StopLossRequest(stop_price=signal["stop"])))
