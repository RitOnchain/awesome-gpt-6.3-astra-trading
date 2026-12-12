---
name: futures-roll-and-specs
description: Explain and compute futures contract specs, margin, roll dates and continuous-contract adjustments.
---

# Futures Roll And Specs

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- contract
- broker margins

## Steps
1. Spec lookup (multiplier, tick, hours).
2. Roll calendar and roll method (volume/OI).
3. Back-adjust vs ratio-adjust explanation.

## Output
- Spec card

## Rules
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
