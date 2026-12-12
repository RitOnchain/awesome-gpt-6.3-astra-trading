---
name: order-ticket-checker
description: Sanity-check an order ticket (side, qty, price, type, TIF, account) to catch fat-finger errors before submission.
---

# Order Ticket Checker

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** low

## Inputs
- order ticket fields
- last price
- account type

## Steps
1. Compare limit price to last price; flag > 3% away for liquid stocks.
2. Check side matches intent; check qty vs typical size.
3. Confirm account is PAPER unless user explicitly says live.
4. Check TIF and extended-hours flags.

## Output
- PASS/FAIL list

## Rules
- Flag, never auto-correct silently
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
