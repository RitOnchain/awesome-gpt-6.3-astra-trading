<div align="center">

[English](README.md) · **日本語** · [简体中文](README.zh-CN.md) · [Español](README.es.md)

<a href="https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome GPT-6.3 Astra Trading: skills, prompts, MCP servers, agents and free tools" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=flat-square&logo=github&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/stargazers)
[![Skills](https://img.shields.io/badge/skills-37-10a37f?style=flat-square)](skills/README.md)
[![Prompts](https://img.shields.io/badge/prompts-109-10a37f?style=flat-square)](prompts/README.md)
[![MCP servers](https://img.shields.io/badge/MCP_servers-1184-10a37f?style=flat-square)](mcp/README.md)
[![Links checked](https://img.shields.io/badge/links_checked-2026--12--12-1f7a5a?style=flat-square)](.github/workflows/checks.yml)
[![Checks](https://img.shields.io/github/actions/workflow/status/RitOnchain/awesome-gpt-6.3-astra-trading/checks.yml?branch=main&style=flat-square&label=checks&logo=github)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/actions/workflows/checks.yml)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1F1E1D?style=flat-square)](CONTRIBUTING.md)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🚀 はじめに](docs/start-here.md)** &nbsp;·&nbsp;
**[🧩 スキル](skills/README.md)** &nbsp;·&nbsp;
**[💬 プロンプト](prompts/README.md)** &nbsp;·&nbsp;
**[🔌 MCP](mcp/README.md)** &nbsp;·&nbsp;
**[🤖 エージェント](agents/README.md)** &nbsp;·&nbsp;
**[🧰 無料ツール](resources/README.md)** &nbsp;·&nbsp;
**[🧮 クオンツ数学](docs/quant-math.md)**

<sub>⭐ 役に立ったらスターをお願いします。新しい AI トレードツールはほぼ毎日 <a href="https://x.com/RitOnchain">@RitOnchain</a> で紹介しています。</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-supported-dark.png"><img alt="AI Trader Library, supported by quants.md" src="assets/sponsors/quants-supported-light.png" width="100%"></picture></a>

</div>

---

## ⚡ これは何？

**OpenAI の GPT-6.3 Astra でより賢くトレードする**ためのすべて。最初のチャートの質問からペーパートレード用エージェントまで：**オリジナルスキル 37 個**、**ワンクリックプロンプト 109 個**、**MCP サーバー 1,184 個**、**エージェントフレームワーク 280 個**、**無料ツール 1,165 個**。リンク確認日 2026-12-12。

- 🧩 **[スキル 37 個](skills/README.md)**：寄り付き前ブリーフ、チャート読解、トレードプラン、バックテスト監査、オプション戦略、リスク管理など。Codex、ChatGPT プロジェクト、API でそのまま使えます。
- 💬 **[15 カテゴリ・109 個のプロンプト](prompts/README.md)**。すべてに **Open in ChatGPT** ボタン付き。
- 🔌 **[MCP サーバー 1,184 個](mcp/README.md)**：ブローカー、マーケットデータ、暗号資産、ニュース、開示資料、チャート、予測市場。[30 個のクイック接続設定](mcp/quick-connect.md)付き。
- 🤖 **[ペーパートレード優先のリファレンスエージェント](agents/reference-agent/README.md)**（コードによるリスクチェック、キルスイッチ、取引ログ付き）と **[オープンソースのエージェントフレームワーク 280 個](agents/README.md)**。
- 🧮 **[クオンツ数学](docs/quant-math.md)**：20 の公式をテスト済みの Python モジュールにまとめました（ケリー、シャープ、VaR、ブラック–ショールズ、ATR ストップなど）。
- 🧰 **[無料ツール 1,165 個](resources/README.md)**：データ、バックテスト、チャート、クオンツライブラリ、ブローカー、暗号資産、機械学習、データセット、学習教材。

## 🌌 トレーダーのための GPT-6.3 Astra

| | |
|---|---|
| **コンテキスト** | 105 万トークン（入力 92.2 万、出力 12.8 万）：10-K 全文、1 年分の決算説明会、数年分の日足を 1 回のリクエストで |
| **入力** | テキスト、画像（チャート、取引明細）、音声（決算説明会）。動画は動画ツール経由 |
| **推論** | `low` · `medium` · `high` · `xhigh` · `max`。数時間続くリサーチ向けの persistent モードも |
| **ツール** | Web 検索、コードインタープリター、ホステッドシェル、コンピューター操作、MCP、ファイル検索、スキル |
| **API 料金** | 100 万トークンあたり入力 $8 / 出力 $40 · 入力 27.2 万超：$16 / $60 · Batch は 50% オフ |
| **金融** | Julius DeepFinance で 64.7%（ベンダー発表値） |
| **注意** | OpenAI によると、警告を越えて続けたり頼んでいない操作をしたりする傾向が強めです：発注ツールは必ず承認制に |

出典付きの全数値：**[docs/astra-facts.md](docs/astra-facts.md)**.

## 🧭 GPT-6.3 Astra でこのリポジトリを使う方法

| 使っているもの | やること |
|---|---|
| 💬 **ChatGPT** | [プロンプトページ](prompts/README.md)を開き **Open in ChatGPT** をクリック → モデルメニューで **GPT-6.3 Astra** を選択 → `{placeholders}` を埋め、チャートや CSV を添付。繰り返す作業は[スキル](skills/README.md)をプロジェクトの指示に貼り付け。 |
| 🧑‍💻 **Codex** | [スキル](skills/README.md)を Codex のスキルフォルダにコピーし、MCP サーバーを `~/.codex/config.toml` に追加（[例](mcp/configs/codex-config.toml)）。 |
| 🔧 **API** | [クイックスタート](docs/quickstart.md)と [Python](examples/python) / [TypeScript](examples/typescript) のサンプルから：構造化シグナル、チャート画像の読解、100 万トークンの開示資料、コードインタープリター、リモート MCP。 |
| 🤖 **エージェント開発者** | [リファレンスエージェント](agents/reference-agent/README.md)をペーパーで動かし、[エージェントフレームワーク](agents/README.md)と [MCP サーバー](mcp/README.md)へ。 |
| 🌱 **トレード初心者** | [0 → プロのロードマップ](docs/start-here.md)：6 つのレベル、それぞれに卒業テスト付き。 |

<div align="center">

**👇 今すぐ試す：Morning market brief**

<a href="https://chatgpt.com/?q=Using%20live%20data%20from%20my%20tools%20only%2C%20build%20today%27s%20pre-market%20brief%20for%20%7Bdate%7D%20%28%7Btimezone%7D%29%3A%20index%20futures%2C%20VIX%2C%20DXY%2C%20US10Y%2C%20oil%2C%20gold%2C%20BTC%20with%20%25%20change%3B%20high-impact%20economic%20events%20with%20ET%20time%2C%20consensus%2C%20prior%3B%20notable%20earnings%3B%20top%205%20movers%20with%20catalysts.%20End%20with%20%27What%20would%20change%20my%20bias%20today%27.%20Cite%20source%20%2B%20timestamp%20for%20every%20number."><img alt="Open in ChatGPT" src="assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>ボタンをクリック → プロンプト入力済みで ChatGPT が開く → モデルメニューで <b>GPT-6.3 Astra</b> を選ぶ → 送信</sub>

</div>

## 🗂️ 目次

| フォルダ | 中身 |
|---|---|
| [`docs/`](docs/start-here.md) | [はじめに](docs/start-here.md) · [Astra の仕様](docs/astra-facts.md) · [クイックスタート](docs/quickstart.md) · [推論エフォート](docs/reasoning-effort.md) · [100 万コンテキスト](docs/long-context.md) · [コンピューター操作](docs/computer-use.md) · [MCP 設定](docs/mcp-setup.md) · [クオンツ数学](docs/quant-math.md) · [用語集](docs/glossary.md) |
| [`skills/`](skills/README.md) | オリジナルの `SKILL.md` 37 個 |
| [`prompts/`](prompts/README.md) | 15 カテゴリ・109 個のプロンプト、ワンクリックで ChatGPT へ |
| [`mcp/`](mcp/README.md) | カテゴリ別 MCP サーバー 1,184 個、クイック接続、設定例 |
| [`agents/`](agents/README.md) | リファレンスエージェント（標準はペーパー）とエージェントフレームワーク 280 個 |
| [`examples/`](examples/README.md) | Python、TypeScript、cURL、コンピューター操作のサンプル |
| [`resources/`](resources/README.md) | 無料ツール・サービス 1,165 個と [X で共有されたワークフロー](resources/from-x.md) |

## 🏆 おすすめトップ 10

| # | 用途 | おすすめ | 内容 | ★ |  |
|---|---|---|---|---|---|
| 1 | 無料マーケットデータ | **[yfinance](https://github.com/ranaroussi/yfinance)** | Download market data from Yahoo! Finance's API | 26,151 | [もっと見る →](resources/market-data.md) |
| 2 | リサーチ基盤 | **[OpenBB](https://github.com/openbq-org/OpenBB)** | Open Data Platform for analysts, quants and AI agents. | 76,298 | [もっと見る →](resources/market-data.md) |
| 3 | バックテスト | **[backtrader](https://github.com/mementum/backtrader)** | Python Backtesting library for trading strategies | 23,903 | [もっと見る →](resources/backtesting.md) |
| 4 | 株式向け MCP | **[alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server)** | Alpaca’s official MCP Server lets you trade stocks, ETFs, crypto, and options, run data… | 1,172 | [もっと見る →](mcp/brokers.md) |
| 5 | 予測市場向け MCP | **[polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server)** | AI-Powered MCP Server for Polymarket - Enable Claude to trade prediction markets with 45… | 779 | [もっと見る →](mcp/prediction-markets.md) |
| 6 | マルチエージェント | **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | TradingAgents: Towards Agentic Finance Research | 126,144 | [もっと見る →](agents/README.md) |
| 7 | テクニカル分析ライブラリ | **[ta](https://github.com/bukosabino/ta)** | Technical Analysis Library using Pandas and Numpy | 5,283 | [もっと見る →](resources/charting-and-ta.md) |
| 8 | チャート | **[lightweight-charts](https://github.com/tradingview/lightweight-charts)** | Performant financial charts built with HTML5 canvas | 18,267 | [もっと見る →](resources/charting-and-ta.md) |
| 9 | ポートフォリオ最適化 | **[Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib)** | Portfolio Optimization in Python | 4,662 | [もっと見る →](resources/quant-libraries.md) |
| 10 | コード付き講座 | **[machine-learning-for-trading](https://github.com/stefan-jansen/machine-learning-for-trading)** | Code for Machine Learning for Trading, 3rd edition — from data sourcing to live execution. | 22,347 | [もっと見る →](resources/quant-libraries.md) |

## 🧩 スキル一覧

| # | スキル | 内容（英語） | エフォート |
|---|---|---|---|
| 1 | [premarket-brief](skills/premarket-brief/SKILL.md) | Build a concise pre-market brief: overnight moves, macro calendar, earnings, news catalysts… | `medium` |
| 2 | [chart-image-reader](skills/chart-image-reader/SKILL.md) | Read a chart screenshot and return a structured technical read: timeframe, trend, levels,… | `medium` |
| 3 | [candlestick-pattern-scanner](skills/candlestick-pattern-scanner/SKILL.md) | Detect candlestick patterns in OHLCV data with code (not by eye) and explain context | `high` |
| 4 | [multi-timeframe-analyst](skills/multi-timeframe-analyst/SKILL.md) | Top-down multi-timeframe analysis (weekly → daily → 4h → 1h) producing aligned bias, levels… | `high` |
| 5 | [trade-plan-builder](skills/trade-plan-builder/SKILL.md) | Turn an idea into a complete written trade plan with entry, stop, targets, size and checklist | `medium` |
| 6 | [position-sizer](skills/position-sizer/SKILL.md) | Compute position size for stocks, futures, options, forex and crypto (incl | `low` |
| 7 | [risk-guardian](skills/risk-guardian/SKILL.md) | Act as a risk manager that reviews every proposed order against hard limits and portfolio… | `medium` |
| 8 | [order-ticket-checker](skills/order-ticket-checker/SKILL.md) | Sanity-check an order ticket (side, qty, price, type, TIF, account) to catch fat-finger… | `low` |
| 9 | [earnings-teardown](skills/earnings-teardown/SKILL.md) | Analyse an earnings release, 10-Q/10-K and call transcript: beats/misses, guidance, margins,… | `xhigh` |
| 10 | [10k-deep-dive](skills/10k-deep-dive/SKILL.md) | Use the 1M context to read full 10-K(s) and produce a structured business and risk analysis. | `xhigh` |
| 11 | [options-strategist](skills/options-strategist/SKILL.md) | Design and compare options strategies for a view (direction, volatility, time) with payoff,… | `high` |
| 12 | [iv-surface-analyst](skills/iv-surface-analyst/SKILL.md) | Analyse implied volatility: IV rank/percentile, term structure, skew, and expected move… | `high` |
| 13 | [crypto-token-due-diligence](skills/crypto-token-due-diligence/SKILL.md) | Due-diligence a crypto token: tokenomics, unlocks, holders, liquidity, contract risk,… | `high` |
| 14 | [onchain-flow-analyst](skills/onchain-flow-analyst/SKILL.md) | Interpret on-chain flows: exchange in/outflows, whale moves, stablecoin supply, funding and OI. | `high` |
| 15 | [perp-funding-basis](skills/perp-funding-basis/SKILL.md) | Analyse perpetual futures funding, basis and open interest to find crowded positioning or… | `high` |
| 16 | [prediction-market-analyst](skills/prediction-market-analyst/SKILL.md) | Evaluate prediction-market contracts (Polymarket/Kalshi): implied probability vs your… | `high` |
| 17 | [macro-regime-detector](skills/macro-regime-detector/SKILL.md) | Classify the macro regime (growth/inflation quadrants, liquidity, risk-on/off) from free… | `high` |
| 18 | [news-sentiment-scorer](skills/news-sentiment-scorer/SKILL.md) | Score news headlines/articles for sentiment, relevance and novelty per ticker. | `low` |
| 19 | [backtest-generator](skills/backtest-generator/SKILL.md) | Write a correct, bias-free backtest for a described strategy in Python (backtesting.py /… | `xhigh` |
| 20 | [backtest-auditor](skills/backtest-auditor/SKILL.md) | Audit an existing backtest for look-ahead, survivorship, overfitting, data snooping,… | `xhigh` |
| 21 | [strategy-researcher](skills/strategy-researcher/SKILL.md) | Research a strategy idea end to end: hypothesis, literature, data, test design, results,… | `xhigh` |
| 22 | [pine-script-engineer](skills/pine-script-engineer/SKILL.md) | Write, convert or debug TradingView Pine Script v6 indicators and strategies. | `high` |
| 23 | [indicator-coder](skills/indicator-coder/SKILL.md) | Implement any technical indicator in Python (pandas/numpy) with tests against TA-Lib or… | `high` |
| 24 | [trade-journal-coach](skills/trade-journal-coach/SKILL.md) | Turn raw trades into journal entries and coach on behaviour and rule adherence. | `medium` |
| 25 | [performance-analyst](skills/performance-analyst/SKILL.md) | Compute performance stats from a trade list or equity curve and explain them. | `medium` |
| 26 | [trading-psychology-coach](skills/trading-psychology-coach/SKILL.md) | Help the trader handle tilt, FOMO, fear and discipline using CBT-style questions and rules. | `medium` |
| 27 | [watchlist-screener](skills/watchlist-screener/SKILL.md) | Screen a universe with explicit rules (trend, momentum, volume, fundamentals) using code and… | `medium` |
| 28 | [portfolio-optimizer](skills/portfolio-optimizer/SKILL.md) | Build a portfolio with mean-variance, risk parity, HRP or Black-Litterman and stress test it. | `xhigh` |
| 29 | [var-stress-tester](skills/var-stress-tester/SKILL.md) | Compute VaR/CVaR (historical, parametric, Monte Carlo) and scenario stress tests for a… | `high` |
| 30 | [pairs-stat-arb](skills/pairs-stat-arb/SKILL.md) | Find and test cointegrated pairs and design a mean-reversion pairs strategy. | `xhigh` |
| 31 | [forex-session-planner](skills/forex-session-planner/SKILL.md) | Plan FX trades around sessions, rate differentials, and calendar events. | `medium` |
| 32 | [futures-roll-and-specs](skills/futures-roll-and-specs/SKILL.md) | Explain and compute futures contract specs, margin, roll dates and continuous-contract… | `medium` |
| 33 | [sec-filing-watcher](skills/sec-filing-watcher/SKILL.md) | Monitor new SEC filings (8-K, 4, 13D/G, 13F) for a watchlist and summarise material changes. | `medium` |
| 34 | [trading-tutor](skills/trading-tutor/SKILL.md) | Teach trading concepts step by step to beginners with examples and quizzes. | `low` |
| 35 | [agent-builder](skills/agent-builder/SKILL.md) | Scaffold a paper-trading agent: data tools, Astra analysis, risk layer, approvals, journal. | `xhigh` |
| 36 | [mcp-tool-planner](skills/mcp-tool-planner/SKILL.md) | Given connected MCP servers, plan which tools to call and in what order for a trading… | `low` |
| 37 | [research-report-writer](skills/research-report-writer/SKILL.md) | Produce a professional equity/crypto research note (thesis, valuation, catalysts, risks) as a… | `xhigh` |

## 💬 プロンプトのカテゴリ

| # | カテゴリ（英語） | プロンプト数 |
|---|---|---|
| 1 | [Pre-market & daily](prompts/01-premarket-and-daily.md) | 8 |
| 2 | [Chart & candlestick reading](prompts/02-chart-and-candlestick-reading.md) | 9 |
| 3 | [Multi-timeframe analysis](prompts/03-multi-timeframe.md) | 7 |
| 4 | [Earnings, 10-K & fundamentals](prompts/04-earnings-and-filings.md) | 9 |
| 5 | [Options](prompts/05-options.md) | 8 |
| 6 | [Crypto & on-chain](prompts/06-crypto-and-onchain.md) | 8 |
| 7 | [Risk & position sizing](prompts/07-risk-and-position-sizing.md) | 8 |
| 8 | [Backtest generation](prompts/08-backtest-generation.md) | 8 |
| 9 | [Journaling & review](prompts/09-journaling-and-review.md) | 7 |
| 10 | [Psychology](prompts/10-psychology.md) | 6 |
| 11 | [Strategy research](prompts/11-strategy-research.md) | 8 |
| 12 | [Quant math](prompts/12-quant-math.md) | 8 |
| 13 | [Macro & news](prompts/13-macro-and-news.md) | 6 |
| 14 | [Forex & futures](prompts/14-forex-and-futures.md) | 5 |
| 15 | [Prediction markets](prompts/15-prediction-markets.md) | 4 |

## 🔌 MCP クイック接続

リモート MCP サーバー経由で Astra にリアルタイムの市場データを渡します。発注ツールはあなたの承認が必要です：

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

ローカルサーバー（Alpaca ペーパー、yfinance、EDGAR）は Codex で：[mcp/configs](mcp/configs/codex-config.toml) と [30 個のクイック接続スニペット](mcp/quick-connect.md)を参照。

---

## 🌐 @RitOnchain のほかのプロジェクト

| | 内容 |
|---|---|
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | Claude でクオンツトレードを学ぶ：戦略、動くバックテスト、プロンプト |
| **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)** | 検証済みの無料 AI API プロバイダー 89 社と無料モデル 458 個 |
| **[hft.md](https://hft.md/)** | クオンツ金融とトレードの数学をインタラクティブ 3D で：レッスン、公式、面接問題集 |
| **[quants.md](https://quants.md/)** | Claude Code コンポーネントのライブラリ：MCP サーバー、スキル、エージェント、フック |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | Claude Code プラグイン：100 人のシニアエンジニアのチームのようにコーディング |

## 🙌 コントリビュート

使える無料ツール、リンク切れ、より良いプロンプトを見つけたら [Issue を作成](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)するか PR を送ってください：[`data/`](data) を編集して `python scripts/build.py` を実行するだけです。ルールは [CONTRIBUTING.md](CONTRIBUTING.md)。

## ⭐ 応援

役に立ったら **リポジトリにスター** をつけて、**[𝕏 で @RitOnchain をフォロー](https://x.com/intent/follow?screen_name=RitOnchain)** してください。新しい AI トレードツールをほぼ毎日紹介しています。

## ⚖️ ライセンスと免責事項

コード：MIT。文章とデータ：CC BY 4.0。**@RitOnchain** へのクレジットとリンクをお願いします。[LICENSE](LICENSE) を参照。

**教育目的のみで、投資助言ではありません。** 過去の結果は将来のリターンを示しません。モデルは間違えることがあり、自動売買は短時間で損失を出すことがあります。取引と、法律・各ブローカーの規約の順守はご自身の責任です。非公式のコミュニティプロジェクトであり、OpenAI や掲載ツールとは提携していません。[DISCLAIMER](DISCLAIMER.md) をお読みください。

<sub>⚠️ **投資助言ではありません。** トレードでは投資額以上を失うことがあります。まずペーパートレードで試し、リスク上限はコードで管理し、モデルをブローカーにつなぐ前に [DISCLAIMER](DISCLAIMER.md) と [SAFETY](SAFETY.md) を読んでください。</sub>

---

> [!TIP]
> **新しい AI トレードツールが毎週登場しています。** 最高の無料 AI ツール、モデル、トレードのワークフローをほぼ毎日 𝕏 で紹介しています：**[@RitOnchain をフォロー](https://x.com/intent/follow?screen_name=RitOnchain)**。トレードの数学は **[hft.md](https://hft.md)** · Claude Code ツールは **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🚀 Start here](docs/start-here.md)** · **[🧩 Skills](skills/README.md)** · **[💬 Prompts](prompts/README.md)** · **[🔌 MCP](mcp/README.md)** · **[🤖 Agents](agents/README.md)** · **[🧰 Free tools](resources/README.md)** · **[🧮 Quant math](docs/quant-math.md)** · **[🛡️ Safety](SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
