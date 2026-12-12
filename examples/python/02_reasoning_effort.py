"""Same question at three reasoning efforts: compare answer quality, tokens and time.

    python examples/python/02_reasoning_effort.py
Guide: docs/reasoning-effort.md. Start at medium; step up only when the answer is wrong or shallow.
"""
import time

from openai import OpenAI

client = OpenAI()
QUESTION = ("A trader risks 1% per trade with a 45% win rate and 2.2R average win. "
            "What is the expectancy per trade in R, and the probability of 8 losses in a row? Show the maths.")

for effort in ("low", "medium", "high"):
    t0 = time.time()
    r = client.responses.create(model="gpt-6.3-astra", reasoning={"effort": effort}, input=QUESTION)
    u = r.usage
    print(f"\n=== effort={effort} · {time.time() - t0:.1f}s · in={u.input_tokens} out={u.output_tokens} ===")
    print(r.output_text)
