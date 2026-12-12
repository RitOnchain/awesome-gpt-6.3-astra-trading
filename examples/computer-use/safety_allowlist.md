# Computer-use safety allowlist

Astra is more likely than earlier models to continue past warnings or take actions beyond what you asked (OpenAI system card). Treat every computer-use run as untrusted.

- **Allowlist domains** in code (`ALLOWED` in `tradingview_paper.py`). Stop the loop the moment the URL leaves it.
- **Paper accounts only.** Never sign the automated browser into a live broker or exchange.
- **No order panels.** Say so in the prompt *and* block it in code (the example refuses to type "buy", "sell" or "order").
- **Cap the steps** (30 in the example) and watch the window (`headless=False`).
- **Separate browser profile** with no saved passwords, cards or wallet extensions.
- **Screenshots stay local**: they can contain account numbers. Do not log them to shared storage.
- **Kill it fast**: Ctrl+C in the terminal, or close the window.

See [SAFETY.md](../../SAFETY.md) and [docs/computer-use.md](../../docs/computer-use.md).
