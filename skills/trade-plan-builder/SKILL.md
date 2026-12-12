---
name: trade-plan-builder
description: Turn an idea into a complete written trade plan with entry, stop, targets, size and checklist. Use before any entry.
---

# Trade Plan Builder

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- symbol, direction, thesis
- account equity, risk % per trade
- current price + ATR or bars

## Steps
1. Restate thesis in one sentence and the evidence for it.
2. Choose entry type (limit/stop) and exact level.
3. Set stop at structural invalidation; cross-check with 1.5-2× ATR.
4. Set targets at next levels; compute R multiples.
5. Compute size = (equity × risk%) / |entry − stop|; round down.
6. Run pre-trade checklist: event risk, liquidity, correlation with open positions, spread.

## Output
- Plan card + JSON matching trade_signal schema
- Checklist with pass/fail

## Rules
- Reject plans with R:R < 1.5 unless user overrides
- Never omit the stop
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
