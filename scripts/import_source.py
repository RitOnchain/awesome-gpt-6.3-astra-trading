"""One-off importer: maintainer's master research document (markdown) -> data/*.json.

    python scripts/import_source.py path/to/source.md

Writes data/directory.json, data/services.json, data/quick-connect.json and data/from-x.json.
After the import, data/*.json is the source of truth: edit it directly and run scripts/build.py.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# section number -> (page, title)
PAGES = {
    "15": ("mcp", "MCP servers"),
    "16": ("agents/README.md", "LLM trading agents and multi-agent frameworks"),
    "17": ("resources/skills-and-prompts.md", "Agent skills and prompt collections"),
    "18": ("resources/charting-and-ta.md", "Charting, candlestick and technical-analysis tools"),
    "19": ("resources/market-data.md", "Free market data APIs and libraries"),
    "20": ("resources/backtesting.md", "Backtesting engines and algo-trading frameworks"),
    "21": ("resources/quant-libraries.md", "Quant, portfolio, risk and options libraries"),
    "22": ("resources/brokers-and-exchanges.md", "Broker and exchange SDKs, paper trading"),
    "23": ("resources/crypto-defi-onchain.md", "Crypto, DeFi, on-chain and prediction-market tools"),
    "24": ("resources/financial-ml.md", "Financial ML, time-series and forecasting models"),
    "25": ("resources/datasets.md", "Datasets"),
    "26": ("resources/learning.md", "Learning resources"),
}
MCP_PAGES = {
    "Brokers": ("mcp/brokers.md", "Brokers and stock trading"),
    "Crypto exchanges": ("mcp/crypto-onchain.md", "Crypto exchanges, on-chain and DeFi"),
    "On-chain": ("mcp/crypto-onchain.md", "Crypto exchanges, on-chain and DeFi"),
    "Prediction": ("mcp/prediction-markets.md", "Prediction markets"),
    "News": ("mcp/news-filings.md", "News, filings, earnings and sentiment"),
    "Charting": ("mcp/charting-ta.md", "Charting, technical analysis and quant"),
    "Market data": ("mcp/market-data.md", "Market data, fundamentals and macro"),
}
# Neutral English topics for the X posts (source titles were hype or non-English). 10 and 21 are off-topic: dropped.
X_TOPICS = {
    1: "The parts of a trading harness, and which setup fits stocks, options or crypto",
    2: "10 free open-source projects for Polymarket trading systems",
    3: "20 GitHub repos for the stack under an AI trading agent",
    4: "10 open-source tools for an always-on AI trading system: data, signals, backtests, orders, review",
    5: "Free open-source alternatives to a paid pro-trader tool stack",
    6: "20 GitHub repos that turn one AI agent into a research and trading desk",
    7: "quant-trading-math: tested Python formulas so the model doesn't do mental math",
    8: "6 open-source trading engines on GitHub",
    9: "20 open-source repos from large financial firms to study before letting AI trade",
    11: "10 open-source components for automated AI trading",
    12: "20 repos that give an AI trading agent data, backtests and execution",
    13: "Using GPT-6.3 Astra for strategy research (opinion thread)",
    14: "10 free GitHub tools for a cloud research desk",
    15: "Fastest-growing finance + AI repos of the week (late Nov)",
    16: "The unglamorous infrastructure behind working AI trading agents",
    17: "A repo of 67 trading skills and prompts",
    18: "Fastest-growing finance + AI repos of the week (Dec)",
    19: "20 repos to give an AI agent before its first trade, starting with historical data",
    20: "10 open-source projects for building Polymarket trading systems",
    22: "Why a trading bot needs data, a wallet and backtests under the model",
    23: "Prompting GPT-6.3 Astra vs 6.2: AGENTS.md defaults and the 272K pricing line",
    24: "10 free GitHub repos for a laptop AI research desk",
    25: "20 repos for agent market data, research workflow and backtesting",
    26: "Kronos and other fast-growing finance repos of the week",
}
CJK = re.compile(r"[぀-ヿ㐀-鿿가-힯]")


def clean_desc(text: str) -> str:
    """English only: drop Chinese/Japanese/Korean passages from mixed descriptions."""
    text = text.strip()
    if text and len(CJK.findall(text)) > len(text) * 0.2:
        return "Chinese- or Japanese-language project; see the repo README."
    if CJK.search(text):
        parts = re.split(r"\s+(?:/|·|\||—|-)\s+|\s*｜\s*|(?<=[.!?。])\s*", text)
        text = " ".join(s for s in parts if s and not CJK.search(s)).strip()
        text = re.sub(r"\s*[^\x00-\u2fff\uff00-\uffff]+", "", text) if CJK.search(text) else text
        text = CJK.sub("", text).strip(" ,;:-/·|") or "Chinese- or Japanese-language project; see the repo README."
    return text


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def stars(v: str):
    v = v.replace(",", "").strip()
    return int(v) if v.isdigit() else None


def main(src: str) -> None:
    lines = pathlib.Path(src).read_text().splitlines()
    sections, services, quick, xposts, xrepos = {}, [], [], [], []
    sec = group = None
    in_code = False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^## (\d+B?)\. ", line)
        if m:
            sec, group = m.group(1), None
            continue
        if line.startswith("### 15.8") or line.startswith("### 27.1"):
            sec = line.split()[1]
            continue
        if line.startswith("#### ") or (sec == "15" and line.startswith("### ") and not line.startswith("### 15.")):
            group = line.lstrip("#").strip()
            continue
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        c = cells(line)
        if c[0] in ("#", "Name", "Term"):
            continue
        if sec in PAGES and group:
            base = group.split(" — ")[0]
            if sec == "15":
                key = next(k for k in MCP_PAGES if base.startswith(k))
                page, title = MCP_PAGES[key]
                kind = "directory" if "more servers" in group else "ranked"
            else:
                page, title = PAGES[sec]
                kind = "ranked"
            if len(c) == 8:
                row = dict(name=c[1], desc=c[2], why=c[3], stars=stars(c[4]), activity=c[5], free=c[6], link=c[7])
            elif len(c) == 5:
                row = dict(name=c[1], desc=c[2], why=c[3], stars=None, activity="", free="", link=c[4])
            else:
                raise SystemExit(f"line {i + 1}: unexpected {len(c)} cells")
            row["desc"] = clean_desc(row["desc"])
            row["why"] = re.sub(r" from section \d+", "", row["why"]).replace("effort levels", "the effort levels in docs/reasoning-effort.md")
            s = sections.setdefault(page, {"page": page, "title": title, "groups": {}})
            g = s["groups"].setdefault(base, {"title": base, "why": row["why"], "rows": [], "more": []})
            (g["more"] if kind == "directory" else g["rows"]).append({k: v for k, v in row.items() if k != "why"})
        elif sec == "19B" and group:
            services.append(dict(group=group, name=c[0], desc=c[1], free=c[2], link=c[3]))
        elif sec == "27":
            n = int(c[0])
            if n in X_TOPICS:
                xposts.append(dict(topic=X_TOPICS[n], bookmarks=int(c[2].replace(",", "")), link=c[3]))
        elif sec == "27.1":
            xrepos.append(dict(name=c[1], link=c[2]))
    # 15.8 quick-connect snippets
    text = "\n".join(lines)
    block = text.split("### 15.8", 1)[1].split("\n## 16.", 1)[0]
    for m in re.finditer(r"\*\*(.+?)\*\* \((https?://\S+?)\) — (.*?)\n```(\w+)\n(.*?)```", block, re.S):
        quick.append(dict(name=m.group(1), link=m.group(2), desc=clean_desc(m.group(3)), lang=m.group(4), snippet=m.group(5).strip()))

    out = []
    for s in sections.values():
        groups = []
        for g in s["groups"].values():
            seen = set()
            for key in ("rows", "more"):
                uniq = []
                for r in g[key]:
                    if r["link"] not in seen:
                        seen.add(r["link"]); uniq.append(r)
                g[key] = uniq
            groups.append(g)
        out.append({**s, "groups": groups})
    DATA.mkdir(exist_ok=True)
    dump = lambda name, obj: (DATA / name).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")
    dump("directory.json", out)
    dump("services.json", services)
    dump("quick-connect.json", quick)
    dump("from-x.json", {"posts": xposts, "repos": xrepos})
    n = sum(len(g["rows"]) + len(g["more"]) for s in out for g in s["groups"])
    print(f"directory: {len(out)} pages, {n} rows · services {len(services)} · quick-connect {len(quick)} · X posts {len(xposts)} + repos {len(xrepos)}")


if __name__ == "__main__":
    main(sys.argv[1])
