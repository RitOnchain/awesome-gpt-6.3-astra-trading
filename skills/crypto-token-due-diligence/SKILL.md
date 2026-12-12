---
name: crypto-token-due-diligence
description: Due-diligence a crypto token: tokenomics, unlocks, holders, liquidity, contract risk, narrative.
---

# Crypto Token Due Diligence

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- token name/contract/chain
- tools: explorer, DexScreener, DefiLlama, CoinGecko MCPs

## Steps
1. Supply: circulating, total, FDV, unlock schedule.
2. Holder concentration and team/VC wallets.
3. Liquidity depth on DEX/CEX; volume quality.
4. Contract checks: verified, mint/blacklist functions, proxy/upgradeability, honeypot checks.
5. Protocol fundamentals: TVL, fees, revenue.
6. Narrative and catalysts; red flags.

## Output
- Scorecard (0-10 per area) + red flags

## Rules
- Never call a token 'safe'; list unknowns
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
