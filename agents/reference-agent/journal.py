"""Append-only JSONL journal: every input, signal, risk decision and order goes here."""
import datetime as dt
import json
import os

JOURNAL = os.getenv("JOURNAL_FILE", "journal.jsonl")


def journal(event: str, **data) -> None:
    row = {"ts": dt.datetime.now(dt.timezone.utc).isoformat(), "event": event, **data}
    with open(JOURNAL, "a") as f:
        f.write(json.dumps(row, default=str) + "\n")
