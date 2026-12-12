---
name: chart-image-reader
description: Read a chart screenshot and return a structured technical read: timeframe, trend, levels, patterns, indicators, invalidation. Use when a user uploads a chart image.
---

# Chart Image Reader

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- chart image(s)
- optional: symbol, timeframe, user's question

## Steps
1. Identify symbol/timeframe from the image; ask if unreadable.
2. Describe trend using swing highs/lows (HH/HL, LH/LL) and position vs visible moving averages.
3. Read key levels from the price axis; give prices only if readable, else describe relative location.
4. Identify candlestick patterns in the last 10 bars and chart patterns (flags, triangles, H&S, double tops).
5. Read indicator panes (RSI, MACD, volume) and note divergences.
6. Give bull case, bear case, and the level that invalidates each.

## Output
- Structured block: Timeframe, Trend, Levels, Patterns, Indicators, Volume, Bull case, Bear case, Invalidation, Confidence (0-100)

## Rules
- Say 'unreadable' instead of guessing
- Do not give personalised buy/sell advice; give scenarios
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
