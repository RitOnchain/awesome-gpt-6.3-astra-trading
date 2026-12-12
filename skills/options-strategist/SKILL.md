---
name: options-strategist
description: Design and compare options strategies for a view (direction, volatility, time) with payoff, Greeks and risk.
---

# Options Strategist

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- underlying, view, horizon
- option chain (strikes, IV, bid/ask)
- risk budget

## Steps
1. Classify view: direction × vol × time.
2. Shortlist 3 strategies (e.g., debit spread, credit spread, calendar).
3. Compute max profit/loss, breakevens, POP (approx from deltas or BS), Greeks via code.
4. Compare liquidity (spreads, OI).
5. Recommend the best fit and adjustments/exit rules.

## Output
- Comparison table + payoff chart code

## Rules
- Never suggest undefined-risk strategies to beginners without a warning
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
