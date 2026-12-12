"""Quant math for traders: every formula from docs/quant-math.md as plain functions.

    pip install numpy pandas scipy
    python -m pytest tests/        # runs the checks in tests/test_quant_math.py

Returns are simple per-period returns unless stated. Education only, not financial advice.
"""
import math

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew

def position_size(equity, risk_frac, entry, stop, multiplier=1.0):
    per_unit = abs(entry - stop) * multiplier
    return 0 if per_unit == 0 else math.floor(equity * risk_frac / per_unit)


def r_multiple(entry, exit, stop, side="long"):
    risk = (entry - stop) if side == "long" else (stop - entry)
    pnl = (exit - entry) if side == "long" else (entry - exit)
    return pnl / risk
def expectancy(r_list):
    r = np.asarray(r_list); w, l = r[r > 0], r[r <= 0]
    p = len(w) / len(r)
    return p * (w.mean() if len(w) else 0) + (1 - p) * (l.mean() if len(l) else 0)


def kelly_binary(p, b): return p - (1 - p) / b
def kelly_continuous(mu, sigma, rf=0.0): return (mu - rf) / sigma**2
# Use 0.25-0.5 x Kelly in practice; estimates of p and b are noisy.


def sharpe(r, rf=0.0, periods=252):
    ex = np.asarray(r) - rf / periods
    return ex.mean() / ex.std(ddof=1) * np.sqrt(periods)
def sortino(r, rf=0.0, periods=252):
    ex = np.asarray(r) - rf / periods
    downside = np.sqrt(np.mean(np.minimum(ex, 0) ** 2))
    return ex.mean() / downside * np.sqrt(periods)
def cagr(equity, periods=252):
    e = np.asarray(equity); yrs = len(e) / periods
    return (e[-1] / e[0]) ** (1 / yrs) - 1
def calmar(equity, periods=252): return cagr(equity, periods) / abs(max_drawdown(equity))


def drawdown(equity):
    e = pd.Series(equity); return e / e.cummax() - 1
def max_drawdown(equity): return drawdown(equity).min()
def gain_to_recover(dd): return 1 / (1 + dd) - 1   # dd=-0.5 -> 1.0 (100%)


def profit_factor(pnl):
    pnl = np.asarray(pnl); return pnl[pnl > 0].sum() / abs(pnl[pnl < 0].sum())


def risk_of_ruin(p, b, f, ruin=-0.5, n_trades=500, sims=20000, seed=0):
    rng = np.random.default_rng(seed); ruined = 0
    for _ in range(sims):
        eq = 1.0
        for win in rng.random(n_trades) < p:
            eq *= (1 + f * b) if win else (1 - f)
            if eq <= 1 + ruin: ruined += 1; break
    return ruined / sims


def atr(df, n=14):
    h, l, c = df["high"], df["low"], df["close"]
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()
def atr_stop(price, atr_value, k=2.0, side="long"):
    return price - k * atr_value if side == "long" else price + k * atr_value


def var_hist(r, alpha=0.05): return -np.quantile(r, alpha)
def var_param(r, alpha=0.05): r = np.asarray(r); return -(r.mean() + norm.ppf(alpha) * r.std(ddof=1))
def cvar_hist(r, alpha=0.05): r = np.asarray(r); q = np.quantile(r, alpha); return -r[r <= q].mean()
def var_mc(r, alpha=0.05, sims=100000, seed=0):
    r = np.asarray(r); sim = np.random.default_rng(seed).normal(r.mean(), r.std(ddof=1), sims)
    return -np.quantile(sim, alpha)


def realized_vol(r, window=20): return pd.Series(r).rolling(window).std() * np.sqrt(252)
def ewma_vol(r, lam=0.94):
    r = pd.Series(r); return np.sqrt((r**2).ewm(alpha=1 - lam).mean() * 252)
def vol_target_weight(target_vol, current_vol, max_lev=2.0): return min(target_vol / current_vol, max_lev)


def bs(S, K, T, r, sigma, kind="call"):
    d1 = (math.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * math.sqrt(T)); d2 = d1 - sigma * math.sqrt(T)
    if kind == "call":
        price = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2); delta = norm.cdf(d1)
        theta = (-S * norm.pdf(d1) * sigma / (2 * math.sqrt(T)) - r * K * math.exp(-r * T) * norm.cdf(d2)) / 365
    else:
        price = K * math.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1); delta = norm.cdf(d1) - 1
        theta = (-S * norm.pdf(d1) * sigma / (2 * math.sqrt(T)) + r * K * math.exp(-r * T) * norm.cdf(-d2)) / 365
    gamma = norm.pdf(d1) / (S * sigma * math.sqrt(T)); vega = S * norm.pdf(d1) * math.sqrt(T) / 100
    return dict(price=price, delta=delta, gamma=gamma, theta=theta, vega=vega)
def expected_move(straddle_price): return straddle_price            # ~1 s.d. move to expiry
def expected_move_iv(S, iv, days): return S * iv * math.sqrt(days / 365)


def beta(ri, rm): ri, rm = np.asarray(ri), np.asarray(rm); return np.cov(ri, rm)[0, 1] / np.var(rm, ddof=1)


def zscore(x, n=20): x = pd.Series(x); return (x - x.rolling(n).mean()) / x.rolling(n).std()
def half_life(spread):
    s = pd.Series(spread).dropna(); lag = s.shift(1).dropna(); d = (s - s.shift(1)).dropna()
    lam = np.polyfit(lag, d, 1)[0]; return -math.log(2) / lam


def rsi(close, n=14):
    d = close.diff(); up = d.clip(lower=0).ewm(alpha=1/n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)
def macd(close, fast=12, slow=26, signal=9):
    m = close.ewm(span=fast, adjust=False).mean() - close.ewm(span=slow, adjust=False).mean(); s = m.ewm(span=signal, adjust=False).mean()
    return m, s, m - s
def bollinger(close, n=20, k=2): mid = close.rolling(n).mean(); sd = close.rolling(n).std(); return mid - k*sd, mid, mid + k*sd
def vwap(df): tp = (df.high + df.low + df.close) / 3; return (tp * df.volume).cumsum() / df.volume.cumsum()


def deflated_sharpe(r, n_trials, sr_var_trials):
    r = np.asarray(r); T = len(r); sr = r.mean() / r.std(ddof=1)
    g3, g4 = skew(r), kurtosis(r, fisher=False); em = 0.5772156649
    sr0 = math.sqrt(sr_var_trials) * ((1 - em) * norm.ppf(1 - 1/n_trials) + em * norm.ppf(1 - 1/(n_trials * math.e)))
    return norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr**2))


def port_vol(w, cov): w = np.asarray(w); return float(np.sqrt(w @ cov @ w))
def risk_contrib(w, cov): w = np.asarray(w); pv = port_vol(w, cov); return w * (cov @ w) / pv
def inverse_vol_weights(vols): iv = 1 / np.asarray(vols); return iv / iv.sum()


# 6. win rate and payoff
def win_rate(pnl):
    pnl = np.asarray(pnl); return float((pnl > 0).mean())
def payoff_ratio(pnl):
    pnl = np.asarray(pnl); return pnl[pnl > 0].mean() / abs(pnl[pnl < 0].mean())


# 17. breakeven win rate and costs in R
def breakeven_win_rate(b):
    """b = average win / average loss, after costs."""
    return 1 / (1 + b)
def cost_in_r(commission, slippage, risk_per_trade):
    return (commission + slippage) / risk_per_trade


# 18. compounding and leverage decay
def geometric_growth(mu, sigma):
    return mu - sigma**2 / 2
def leveraged_growth(mu, sigma, leverage):
    return leverage * mu - leverage**2 * sigma**2 / 2


# 19. crypto funding and basis, annualised
def funding_apr(funding_8h):
    return funding_8h * 3 * 365
def basis_annualised(future, spot, days):
    return (future / spot - 1) * 365 / days


# 20. prediction-market edge (buying YES at price p with belief q)
def pm_edge(q, p):
    return q - p
def pm_kelly(q, p):
    return (q - p) / (1 - p)
