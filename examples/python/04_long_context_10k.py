"""Full filing teardown in one request using Astra's 1M-token context.

    python examples/python/04_long_context_10k.py aapl_10k.txt aapl_calls_4q.txt
Get filings free with edgartools or sec-edgar-downloader (resources/market-data.md).
Above 272K input tokens the WHOLE request is billed at long-context rates, so this script warns first.
"""
import sys

from openai import OpenAI

filing = open(sys.argv[1]).read()
calls = open(sys.argv[2]).read() if len(sys.argv) > 2 else ""
approx_tokens = (len(filing) + len(calls)) // 4
if approx_tokens > 272_000 and input(f"~{approx_tokens:,} tokens > 272K: long-context pricing applies. Continue? [y/N] ") != "y":
    sys.exit("Stopped. Trim exhibits and keep Items 1, 1A, 7, 7A, 8.")

client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "xhigh"},
    input=[
        {"role": "developer", "content": "You are a buy-side analyst. Quote section names for every claim."},
        {"role": "user", "content": f"<10K>\n{filing}\n</10K>\n<CALLS>\n{calls}\n</CALLS>\nProduce: 1) revenue drivers by segment, 2) margin trend explanations, 3) new or expanded risk factors vs prior year, 4) management tone shifts across calls, 5) 5 questions an analyst should ask, 6) bull/bear thesis table."},
    ],
)
print(resp.output_text)
