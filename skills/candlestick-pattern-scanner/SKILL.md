---
name: candlestick-pattern-scanner
description: Detect candlestick patterns in OHLCV data with code (not by eye) and explain context. Use for 'scan for engulfing/doji/hammer' requests.
---

# Candlestick Pattern Scanner

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- OHLCV CSV or tool access
- pattern list (default: top 20)
- lookback

## Steps
1. Load data in code interpreter; validate columns and sort by time.
2. Compute patterns with TA-Lib CDL functions or explicit rules (body/shadow ratios).
3. Add context: trend over prior 20 bars, location vs 20/50 SMA, volume vs 20-day average.
4. Score each hit: pattern reliability × context alignment.
5. Optional: compute forward 1/5/10-bar returns for each pattern in history to show base rates.

## Output
- Table: date | pattern | direction | context | score | forward returns (historical)
- Short summary of the most meaningful recent signals

## Rules
- Patterns alone are weak; always report base rates and sample size
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
