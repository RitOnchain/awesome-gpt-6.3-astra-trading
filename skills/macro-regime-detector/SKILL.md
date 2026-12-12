---
name: macro-regime-detector
description: Classify the macro regime (growth/inflation quadrants, liquidity, risk-on/off) from free macro data.
---

# Macro Regime Detector

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- FRED series (CPI, PMI proxies, unemployment, yields, credit spreads)
- asset prices

## Steps
1. Compute trends and z-scores of growth and inflation proxies.
2. Classify into quadrant.
3. Check yield curve, credit spreads, dollar.
4. Map regime to historically favoured assets with caveats.

## Output
- Regime card + supporting chart code

## Rules
- Historical mappings are tendencies, not rules
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
