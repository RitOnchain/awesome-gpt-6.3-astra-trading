<div align="center">

{{LANG_BAR}}

<a href="https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome GPT-6.3 Astra Trading: skills, prompts, MCP servers, agents and free tools" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=flat-square&logo=github&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/stargazers)
[![Skills](https://img.shields.io/badge/skills-{{C_SKILLS}}-10a37f?style=flat-square)](skills/README.md)
[![Prompts](https://img.shields.io/badge/prompts-{{C_PROMPTS}}-10a37f?style=flat-square)](prompts/README.md)
[![MCP servers](https://img.shields.io/badge/MCP_servers-{{C_MCP_RAW}}-10a37f?style=flat-square)](mcp/README.md)
[![Links checked](https://img.shields.io/badge/links_checked-{{CHECKED_BADGE}}-1f7a5a?style=flat-square)](.github/workflows/checks.yml)
[![Checks](https://img.shields.io/github/actions/workflow/status/RitOnchain/awesome-gpt-6.3-astra-trading/checks.yml?branch=main&style=flat-square&label=checks&logo=github)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/actions/workflows/checks.yml)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1F1E1D?style=flat-square)](CONTRIBUTING.md)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🚀 Start here](docs/start-here.md)** &nbsp;·&nbsp;
**[🧩 Skills](skills/README.md)** &nbsp;·&nbsp;
**[💬 Prompts](prompts/README.md)** &nbsp;·&nbsp;
**[🔌 MCP](mcp/README.md)** &nbsp;·&nbsp;
**[🤖 Agents](agents/README.md)** &nbsp;·&nbsp;
**[🧰 Free tools](resources/README.md)** &nbsp;·&nbsp;
**[🧮 Quant math](docs/quant-math.md)**

<sub>⭐ If this saves you time, star the repo so others can find it, and follow <a href="https://x.com/RitOnchain">@RitOnchain</a> for new AI trading tools almost every day.</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-supported-dark.png"><img alt="AI Trader Library, supported by quants.md" src="assets/sponsors/quants-supported-light.png" width="100%"></picture></a>

</div>

---

## ⚡ What is this?

Everything you need to **trade smarter with OpenAI's GPT-6.3 Astra**, from your first chart question to a paper-trading agent: **{{C_SKILLS}} original skills**, **{{C_PROMPTS}} one-click prompts**, **{{C_MCP}} MCP servers**, **{{C_AGENTS}} agent frameworks** and **{{C_TOOLS_ALL}} free tools**. Links checked on {{CHECKED}}.

- 🧩 **[{{C_SKILLS}} skills](skills/README.md)**: pre-market brief, chart reader, trade plan, backtest auditor, options strategist, risk guardian and more. Drop-in for Codex, ChatGPT projects or the API.
- 💬 **[{{C_PROMPTS}} prompts in {{C_CATEGORIES}} categories](prompts/README.md)**, each with an **Open in ChatGPT** button.
- 🔌 **[{{C_MCP}} MCP servers](mcp/README.md)** for brokers, market data, crypto, news, filings, charting and prediction markets, plus [30 quick-connect configs](mcp/quick-connect.md).
- 🤖 **[A paper-first reference agent](agents/reference-agent/README.md)** with risk checks in code, a kill switch and a journal, and **[{{C_AGENTS}} open-source agent frameworks](agents/README.md)**.
- 🧮 **[Quant math](docs/quant-math.md)**: 20 formulas as one tested Python module (Kelly, Sharpe, VaR, Black-Scholes, ATR stops…).
- 🧰 **[{{C_TOOLS_ALL}} free tools](resources/README.md)** for data, backtesting, charting, quant libraries, brokers, crypto, ML, datasets and learning.

## 🌌 GPT-6.3 Astra for traders

| | |
|---|---|
| **Context** | 1.05M tokens (922K in, 128K out): a full 10-K, a year of call transcripts or years of daily bars in one request |
| **Inputs** | Text, images (charts, statements), audio (earnings calls); video through the video tool |
| **Reasoning** | `low` · `medium` · `high` · `xhigh` · `max`, plus persistent mode for research that runs for hours |
| **Tools** | Web search, code interpreter, hosted shell, computer use, MCP, file search, skills |
| **API price** | $8 in / $40 out per 1M tokens · above 272K input: $16 / $60 · Batch 50% off |
| **Finance** | 64.7% on Julius DeepFinance (vendor-reported) |
| **Watch out** | OpenAI says it is more likely to continue past warnings or take actions beyond what you asked: keep order tools approval-gated |

All numbers with sources: **[docs/astra-facts.md](docs/astra-facts.md)**.

## 🧭 How to use this repo with GPT-6.3 Astra

| You use… | Do this |
|---|---|
| 💬 **ChatGPT** | Open any [prompt page](prompts/README.md), click **Open in ChatGPT**, pick **GPT-6.3 Astra** in the model menu, fill the `{placeholders}`, attach your chart or CSV. For a repeat job, paste a [skill](skills/README.md) into a project's instructions. |
| 🧑‍💻 **Codex** | Copy the [skills](skills/README.md) into your Codex skills folder and add MCP servers to `~/.codex/config.toml` ([example](mcp/configs/codex-config.toml)). |
| 🔧 **The API** | Start with the [quickstart](docs/quickstart.md) and the [Python](examples/python) / [TypeScript](examples/typescript) examples: structured signals, chart vision, 1M-token filings, code interpreter, remote MCP. |
| 🤖 **Agent builders** | Run the [reference agent](agents/reference-agent/README.md) on paper, then explore the [agent frameworks](agents/README.md) and [MCP servers](mcp/README.md). |
| 🌱 **New to trading** | Follow the [0 → pro roadmap](docs/start-here.md): six levels, each with a graduation test. |

<div align="center">

**👇 Try one now: {{FIRST_PROMPT_TITLE}}**

{{FIRST_PROMPT_BUTTON}}

<sub>Click the button → ChatGPT opens with the prompt filled in → pick <b>GPT-6.3 Astra</b> in the model menu → send</sub>

</div>

## 🗂️ Contents

| Folder | What's inside |
|---|---|
| [`docs/`](docs/start-here.md) | [Start here](docs/start-here.md) · [Astra facts](docs/astra-facts.md) · [Quickstart](docs/quickstart.md) · [Reasoning effort](docs/reasoning-effort.md) · [1M context](docs/long-context.md) · [Computer use](docs/computer-use.md) · [MCP setup](docs/mcp-setup.md) · [Quant math](docs/quant-math.md) · [Glossary](docs/glossary.md) |
| [`skills/`](skills/README.md) | {{C_SKILLS}} original `SKILL.md` files |
| [`prompts/`](prompts/README.md) | {{C_PROMPTS}} prompts in {{C_CATEGORIES}} categories, one click to ChatGPT |
| [`mcp/`](mcp/README.md) | {{C_MCP}} MCP servers by category, quick-connect snippets, configs |
| [`agents/`](agents/README.md) | Reference agent (paper by default) and {{C_AGENTS}} agent frameworks |
| [`examples/`](examples/README.md) | Python, TypeScript, cURL and computer-use examples |
| [`resources/`](resources/README.md) | {{C_TOOLS_ALL}} free tools and services, plus [workflows shared on X](resources/from-x.md) |

## 🏆 Top 10 picks

{{TABLE_PICKS}}

## 🧩 Skills index

{{TABLE_SKILLS}}

## 💬 Prompt categories

{{TABLE_PROMPTS}}

## 🔌 MCP quick connect

Give Astra live market data through a remote MCP server, with order tools gated behind your approval:

```python
from openai import OpenAI

client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    tools=[{
        "type": "mcp",
        "server_label": "market",
        "server_url": "https://YOUR-MCP-HOST/mcp",
        "require_approval": {"always": {"tool_names": ["place_order", "cancel_order"]}},
    }],
    input="Get the last 60 daily bars for SPY and QQQ and compare their trend strength.",
)
print(resp.output_text)
```

Local servers (Alpaca paper, yfinance, EDGAR) go in Codex: see [mcp/configs](mcp/configs/codex-config.toml) and the [30 quick-connect snippets](mcp/quick-connect.md).

---

## 🌐 More from @RitOnchain

| | What it is |
|---|---|
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | Learn quant trading with Claude: strategies, runnable backtests, prompts |
| **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)** | 89 verified free AI API providers and 458 free models |
| **[hft.md](https://hft.md/)** | Quant finance and the maths behind trading in interactive 3D: lessons, formulas, interview bank |
| **[quants.md](https://quants.md/)** | The library of Claude Code components: MCP servers, skills, agents, hooks |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | A Claude Code plugin: code like a team of 100 senior engineers |

## 🙌 Contribute

Found a free tool that works, a dead link or a better prompt? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose) or send a PR: edit [`data/`](data), run `python scripts/build.py`, done. Rules in [CONTRIBUTING.md](CONTRIBUTING.md).

## ⭐ Support

If this helped you, **star the repo** and **[follow @RitOnchain on 𝕏](https://x.com/intent/follow?screen_name=RitOnchain)** for new AI trading tools almost every day.

## ⚖️ License & disclaimer

Code: MIT. Written content and data: CC BY 4.0. Credit **@RitOnchain** with a link back. See [LICENSE](LICENSE).

**Education only, not financial advice.** Past results do not predict future returns, models make mistakes, and automated trading can lose money fast. You are responsible for your trades and for following the law and each broker's terms. Unofficial community project, not affiliated with OpenAI or any tool listed. Read the [DISCLAIMER](DISCLAIMER.md).

<sub>⚠️ **Not financial advice.** Trading can lose more than you put in. Paper trade first, keep risk limits in code, and read the [DISCLAIMER](DISCLAIMER.md) and [SAFETY](SAFETY.md) rules before you connect any model to a broker.</sub>

{{FOOTER}}
