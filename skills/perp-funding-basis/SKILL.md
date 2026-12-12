---
name: perp-funding-basis
description: Analyse perpetual futures funding, basis and open interest to find crowded positioning or carry trades.
---

# Perp Funding Basis

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- funding history
- OI
- spot and perp prices across venues

## Steps
1. Annualise funding; compare venues.
2. Compute basis for dated futures.
3. Flag extremes (> 2σ).
4. Describe carry trade mechanics and risks (liquidation, venue risk).

## Output
- Table + opportunities list with risks

## Rules
- Paper/testnet only for execution
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
