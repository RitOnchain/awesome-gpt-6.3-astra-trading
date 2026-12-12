"""Send years of daily bars and let Astra compute indicators in the code interpreter (no mental math).

    pip install openai yfinance
    python examples/python/05_ohlcv_years.py SPY 10y
"""
import sys

import yfinance as yf
from openai import OpenAI

symbol = sys.argv[1] if len(sys.argv) > 1 else "SPY"
period = sys.argv[2] if len(sys.argv) > 2 else "5y"
bars = yf.download(symbol, period=period, interval="1d", auto_adjust=True, progress=False)
bars.columns = [c[0].lower() if isinstance(c, tuple) else c.lower() for c in bars.columns]
csv = bars[["open", "high", "low", "close", "volume"]].round(2).to_csv()

client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "high"},
    tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
    input=f"{symbol} daily OHLCV (source: Yahoo Finance via yfinance, last row = latest):\n{csv}\n"
          "In code: compute RSI(14), ATR(14), 20/50/200 SMA and the max drawdown. Report the latest values in a table and describe the trend regime.",
)
print(resp.output_text)
