"""Get ONE trade idea (or neutral) as strict JSON, then check it with the risk layer before anything else.

    pip install openai yfinance
    python examples/python/07_structured_signal.py NVDA
"""
import json
import pathlib
import sys

import yfinance as yf
from openai import OpenAI

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "agents" / "reference-agent"))
from schema import TRADE_SIGNAL  # noqa: E402

symbol = sys.argv[1] if len(sys.argv) > 1 else "NVDA"
bars = yf.download(symbol, period="1y", interval="1d", auto_adjust=True, progress=False).round(2).tail(180).to_csv()

client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "high"},
    input=f"Symbol {symbol}. Daily bars (Yahoo Finance via yfinance):\n{bars}\nAnalyse this data and produce ONE trade idea or neutral.",
    text={"format": {"type": "json_schema", "name": "trade_signal", "schema": TRADE_SIGNAL, "strict": True}},
)
signal = json.loads(resp.output_text)
print(json.dumps(signal, indent=2))
print("\nNext: pass it through agents/reference-agent/risk.py before any order. Education only.")
