**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Crypto & on-chain

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Token due diligence](#token-due-diligence) · [Funding & OI read](#funding--oi-read) · [Exchange flow interpretation](#exchange-flow-interpretation) · [Memecoin risk triage](#memecoin-risk-triage) · [DeFi yield sanity check](#defi-yield-sanity-check) · [Narrative tracker](#narrative-tracker) · [Wallet profiler](#wallet-profiler) · [Perp trade plan](#perp-trade-plan)

## Token due diligence

`#6.1` · effort **`high`**

```text
Due-diligence {token} on {chain} using my explorer/DEX/DefiLlama tools: supply, FDV, unlocks, holder concentration, liquidity, contract permissions (mint, blacklist, proxy), TVL/fees. Scorecard + red flags.
```

<a href="https://chatgpt.com/?q=Due-diligence%20%7Btoken%7D%20on%20%7Bchain%7D%20using%20my%20explorer%2FDEX%2FDefiLlama%20tools%3A%20supply%2C%20FDV%2C%20unlocks%2C%20holder%20concentration%2C%20liquidity%2C%20contract%20permissions%20%28mint%2C%20blacklist%2C%20proxy%29%2C%20TVL%2Ffees.%20Scorecard%20%2B%20red%20flags."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Funding & OI read

`#6.2` · effort **`high`**

```text
From funding rates, OI and price for {asset} across venues (data provided), describe positioning, crowding, and squeeze risk; annualise funding.
```

<a href="https://chatgpt.com/?q=From%20funding%20rates%2C%20OI%20and%20price%20for%20%7Basset%7D%20across%20venues%20%28data%20provided%29%2C%20describe%20positioning%2C%20crowding%2C%20and%20squeeze%20risk%3B%20annualise%20funding."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Exchange flow interpretation

`#6.3` · effort **`high`**

```text
Interpret these exchange inflow/outflow and stablecoin supply series for BTC/ETH over 30 days; regime call and confidence.
```

<a href="https://chatgpt.com/?q=Interpret%20these%20exchange%20inflow%2Foutflow%20and%20stablecoin%20supply%20series%20for%20BTC%2FETH%20over%2030%20days%3B%20regime%20call%20and%20confidence."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Memecoin risk triage

`#6.4` · effort **`medium`**

```text
For this new token {contract}, list instant red flags (liquidity locked?, dev holdings, mint authority, honeypot tests, top holders) from tool data. Default answer: high risk.
```

<a href="https://chatgpt.com/?q=For%20this%20new%20token%20%7Bcontract%7D%2C%20list%20instant%20red%20flags%20%28liquidity%20locked%3F%2C%20dev%20holdings%2C%20mint%20authority%2C%20honeypot%20tests%2C%20top%20holders%29%20from%20tool%20data.%20Default%20answer%3A%20high%20risk."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## DeFi yield sanity check

`#6.5` · effort **`high`**

```text
Is this yield {pool, APY} sustainable? Break down source (fees vs emissions), IL risk, smart-contract and depeg risk, and realistic net APY.
```

<a href="https://chatgpt.com/?q=Is%20this%20yield%20%7Bpool%2C%20APY%7D%20sustainable%3F%20Break%20down%20source%20%28fees%20vs%20emissions%29%2C%20IL%20risk%2C%20smart-contract%20and%20depeg%20risk%2C%20and%20realistic%20net%20APY."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Narrative tracker

`#6.6` · effort **`medium`**

```text
From these headlines and social posts, cluster crypto narratives this week, rank by momentum, list top tokens per narrative, and flag paid promotion.
```

<a href="https://chatgpt.com/?q=From%20these%20headlines%20and%20social%20posts%2C%20cluster%20crypto%20narratives%20this%20week%2C%20rank%20by%20momentum%2C%20list%20top%20tokens%20per%20narrative%2C%20and%20flag%20paid%20promotion."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Wallet profiler

`#6.7` · effort **`high`**

```text
Profile wallet {address}: holdings, PnL estimate, typical hold time, tokens traded, behaviour pattern; is it worth following? State limitations.
```

<a href="https://chatgpt.com/?q=Profile%20wallet%20%7Baddress%7D%3A%20holdings%2C%20PnL%20estimate%2C%20typical%20hold%20time%2C%20tokens%20traded%2C%20behaviour%20pattern%3B%20is%20it%20worth%20following%3F%20State%20limitations."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Perp trade plan

`#6.8` · effort **`high`**

```text
Plan a perp trade on {asset}: entry, stop, size with leverage {x}, liquidation price, funding cost over {days}, and why the liquidation price must be far beyond the stop. Testnet first.
```

<a href="https://chatgpt.com/?q=Plan%20a%20perp%20trade%20on%20%7Basset%7D%3A%20entry%2C%20stop%2C%20size%20with%20leverage%20%7Bx%7D%2C%20liquidation%20price%2C%20funding%20cost%20over%20%7Bdays%7D%2C%20and%20why%20the%20liquidation%20price%20must%20be%20far%20beyond%20the%20stop.%20Testnet%20first."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
