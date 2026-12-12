---
name: multi-timeframe-analyst
description: Top-down multi-timeframe analysis (weekly → daily → 4h → 1h) producing aligned bias, levels and a trigger plan.
---

# Multi Timeframe Analyst

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- symbol
- bars for 3-4 timeframes or screenshots

## Steps
1. Weekly: primary trend, major levels.
2. Daily: structure, moving averages, recent range.
3. 4h/1h: current swing, entry zones, liquidity pools (equal highs/lows).
4. Check alignment; if conflicting, default to neutral or smaller size.
5. Define trigger (e.g., 1h close above level with volume), stop (structure/ATR), targets (next HTF level).

## Output
- Table per timeframe: trend | levels | notes
- Final plan: bias, trigger, stop, targets, R:R, what cancels the plan

## Rules
- Higher timeframe wins conflicts
- State the data timestamp
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
