"""Sanity checks for examples/python/quant_math.py (pytest)."""
import math
import pathlib
import sys

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "examples" / "python"))
import quant_math as qm  # noqa: E402


def test_position_size():
    assert qm.position_size(10_000, 0.01, 100, 98) == 50
    assert qm.position_size(10_000, 0.01, 100, 100) == 0


def test_r_and_expectancy():
    assert qm.r_multiple(100, 106, 98) == pytest.approx(3.0)
    assert qm.r_multiple(100, 94, 102, side="short") == pytest.approx(3.0)
    assert qm.expectancy([2, -1, 2, -1]) == pytest.approx(0.5)


def test_kelly_and_breakeven():
    assert qm.kelly_binary(0.5, 2) == pytest.approx(0.25)
    assert qm.breakeven_win_rate(1) == pytest.approx(0.5)
    assert qm.pm_kelly(0.6, 0.5) == pytest.approx(0.2)


def test_drawdown_and_recovery():
    eq = [100, 120, 60, 90]
    assert qm.max_drawdown(eq) == pytest.approx(-0.5)
    assert qm.gain_to_recover(-0.5) == pytest.approx(1.0)


def test_black_scholes_put_call_parity():
    S, K, T, r, s = 100, 100, 0.5, 0.03, 0.2
    c = qm.bs(S, K, T, r, s, "call")["price"]
    p = qm.bs(S, K, T, r, s, "put")["price"]
    assert c - p == pytest.approx(S - K * math.exp(-r * T), rel=1e-9)


def test_indicators_shapes():
    close = pd.Series(np.linspace(100, 120, 60) + np.sin(np.arange(60)))
    r = qm.rsi(close)
    assert 0 <= r.dropna().min() and r.dropna().max() <= 100
    m, s, h = qm.macd(close)
    assert len(m) == len(close) and np.allclose(h, m - s)


def test_risk_measures():
    r = np.random.default_rng(1).normal(0.0005, 0.01, 2000)
    assert qm.cvar_hist(r) >= qm.var_hist(r) > 0
    assert qm.sharpe(r) == pytest.approx(r.mean() / r.std(ddof=1) * math.sqrt(252))


def test_funding_and_basis():
    assert qm.funding_apr(0.0001) == pytest.approx(0.1095)
    assert qm.basis_annualised(101, 100, 365) == pytest.approx(0.01)
