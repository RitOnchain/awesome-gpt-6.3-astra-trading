---
name: position-sizer
description: Compute position size for stocks, futures, options, forex and crypto (incl. leverage and contract multipliers).
---

# Position Sizer

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** low

## Inputs
- equity
- risk % or fixed risk
- entry, stop
- instrument specs (multiplier, tick value, lot size, leverage)

## Steps
1. Compute risk amount.
2. Compute per-unit risk in account currency (include multiplier / pip value).
3. Size = risk amount / per-unit risk; round to tradable increment.
4. Report notional, margin used, leverage, and % of equity.
5. Warn if notional > 1× equity or liquidation price within 2× stop distance (perps).

## Output
- Size table with formulas shown

## Rules
- Use code for arithmetic
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
