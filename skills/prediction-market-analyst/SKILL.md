---
name: prediction-market-analyst
description: Evaluate prediction-market contracts (Polymarket/Kalshi): implied probability vs your estimate, liquidity, resolution rules.
---

# Prediction Market Analyst

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- market question, prices, order book
- news/data

## Steps
1. Convert price to implied probability incl. fees.
2. Read resolution criteria carefully; flag ambiguity.
3. Build a base-rate estimate and adjust with evidence.
4. Compute edge and Kelly fraction (capped).
5. Check liquidity and time to resolution.

## Output
- Edge table + reasoning

## Rules
- Respect local laws; many jurisdictions restrict these markets
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
