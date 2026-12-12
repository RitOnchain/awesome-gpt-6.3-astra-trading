---
name: iv-surface-analyst
description: Analyse implied volatility: IV rank/percentile, term structure, skew, and expected move around events.
---

# Iv Surface Analyst

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- option chain(s) across expiries
- historical IV or HV

## Steps
1. Compute ATM IV per expiry → term structure.
2. Compute 25-delta skew.
3. Compute expected move = ATM straddle price.
4. Compare IV vs realised vol (HV20/HV60).
5. Flag event premium (earnings).

## Output
- Tables + plain-language takeaways

## Rules
- Show formulas
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
