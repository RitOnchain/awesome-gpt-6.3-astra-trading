---
name: pairs-stat-arb
description: Find and test cointegrated pairs and design a mean-reversion pairs strategy.
---

# Pairs Stat Arb

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- universe
- prices

## Steps
1. Pre-filter by sector/correlation.
2. Engle-Granger/Johansen tests; half-life.
3. Z-score entry/exit rules; backtest with costs.
4. Rolling stability check.

## Output
- Pair list + backtest

## Rules
- Beware multiple-testing; use OOS
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
