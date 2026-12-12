"""Reference paper-trading agent: data -> Astra analysis (skill) -> JSON signal -> risk layer -> human approval -> paper order -> journal.

    pip install openai yfinance alpaca-py
    export OPENAI_API_KEY=... ALPACA_API_KEY=... ALPACA_SECRET_KEY=...     # Alpaca PAPER keys
    python agents/reference-agent/agent.py SPY QQQ NVDA

Paper by default. Live needs ALLOW_LIVE=1 plus typing LIVE at the prompt. Kill switch: touch /tmp/KILL_TRADING
Education only, not financial advice. Read SAFETY.md first.
"""
import json
import pathlib
import sys

from openai import OpenAI

from journal import journal
from risk import LIMITS, check
from schema import TRADE_SIGNAL
from tools import PAPER, account_state, broker, daily_bars_csv, submit_bracket

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILL = (ROOT / "skills" / "trade-plan-builder" / "SKILL.md").read_text()
client = OpenAI()


def analyse(symbol: str, bars_csv: str) -> dict:
    r = client.responses.create(
        model="gpt-6.3-astra",
        reasoning={"effort": "high"},
        input=[{"role": "developer", "content": SKILL},
               {"role": "user", "content": f"Symbol {symbol}. Daily bars (yfinance):\n{bars_csv}\nReturn the trade_signal JSON only."}],
        text={"format": {"type": "json_schema", "name": "trade_signal", "schema": TRADE_SIGNAL, "strict": True}},
    )
    return json.loads(r.output_text)


def main(watchlist: list[str]) -> None:
    print(f"Mode: {'PAPER' if PAPER else 'LIVE'} · limits: {LIMITS}")
    b = broker()
    for sym in watchlist:
        equity, n_open, pnl = account_state(b)
        signal = analyse(sym, daily_bars_csv(sym))
        ok, why, qty = check(signal, equity, n_open, pnl)
        journal("signal", symbol=sym, signal=signal, ok=ok, reason=why, qty=qty)
        print(f"{sym}: {signal['bias']} · {why}")
        if ok:
            order = submit_bracket(b, signal, qty)
            journal("order", symbol=sym, submitted=bool(order), order_id=getattr(order, "id", None))


if __name__ == "__main__":
    main(sys.argv[1:] or ["SPY", "QQQ"])
