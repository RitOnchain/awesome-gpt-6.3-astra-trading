---
name: premarket-brief
description: Build a concise pre-market brief: overnight moves, macro calendar, earnings, news catalysts and watchlist levels. Use before the open or when asked 'what's happening today'.
---

# Premarket Brief

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- watchlist symbols
- date + timezone
- optional: news feed / MCP tools for quotes, calendar, news

## Steps
1. Fetch index futures, VIX, DXY, 10Y yield, oil, gold, BTC overnight change via tools; never guess numbers.
2. List today's high-impact economic events with ET times, consensus and prior.
3. List earnings before/after the open for watchlist and top-100 market caps.
4. For each watchlist symbol: pre-market % change, gap vs prior close, relative volume, key levels (prior day H/L/C, weekly H/L).
5. Summarise 3-5 market themes; tag each catalyst bullish/bearish/neutral with one-line reason.
6. Flag risk events that argue for smaller size or no trading.

## Output
- Markdown brief ≤ 400 words
- Table: symbol | gap % | RVOL | levels | catalyst
- 'Risk today' line

## Rules
- Every number has a source and timestamp
- Mark missing data as 'n/a', never estimate
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
