"""The risk layer must block bad signals no matter what the model says."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "agents" / "reference-agent"))
import risk  # noqa: E402

BASE = dict(symbol="SPY", bias="long", setup="x", entry=500.0, stop=495.0, targets=[510.0], confidence_0_100=60, invalidation="x", data_timestamp="t")


def sig(**kw):
    return {**BASE, **kw}


def test_ok_and_size(tmp_path, monkeypatch):
    monkeypatch.setattr(risk, "KILL_SWITCH_FILE", str(tmp_path / "nope"))
    ok, why, qty = risk.check(sig(), equity=100_000, open_positions=0, pnl_today=0)
    assert ok and qty == 100            # 0.5% of 100k = 500 risk / $5 per share


def test_blocks(tmp_path, monkeypatch):
    monkeypatch.setattr(risk, "KILL_SWITCH_FILE", str(tmp_path / "nope"))
    assert risk.check(sig(symbol="GME"), 100_000, 0, 0)[1] == "symbol not allowed"
    assert risk.check(sig(bias="neutral"), 100_000, 0, 0)[1] == "neutral"
    assert risk.check(sig(stop=None), 100_000, 0, 0)[1] == "missing entry/stop"
    assert risk.check(sig(stop=505.0), 100_000, 0, 0)[1] == "stop on the wrong side of entry"
    assert risk.check(sig(), 100_000, 5, 0)[1] == "too many positions"
    assert risk.check(sig(), 100_000, 0, -2_000)[1] == "daily loss limit"


def test_kill_switch(tmp_path, monkeypatch):
    k = tmp_path / "KILL"; k.write_text("")
    monkeypatch.setattr(risk, "KILL_SWITCH_FILE", str(k))
    assert risk.check(sig(), 100_000, 0, 0) == (False, "kill switch", 0)
