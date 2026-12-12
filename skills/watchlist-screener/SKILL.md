---
name: watchlist-screener
description: Screen a universe with explicit rules (trend, momentum, volume, fundamentals) using code and data tools.
---

# Watchlist Screener

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- universe
- rules
- data access

## Steps
1. Fetch data; compute filters in code.
2. Rank by score.
3. Output top N with reasons.

## Output
- Ranked table

## Rules
- Show filter values, not just names
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
