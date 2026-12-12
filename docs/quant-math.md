<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Quant math cheat sheet

Every function below is in one tested module, [`examples/python/quant_math.py`](../examples/python/quant_math.py) (`python -m pytest tests/`). All functions assume numpy/pandas; returns are simple daily returns unless stated.

## 1. Position size (fixed fractional)
$$Q = \left\lfloor \frac{E \cdot r}{|P_{entry} - P_{stop}| \cdot M} \right\rfloor$$
E = equity, r = risk fraction, M = contract multiplier (1 for stocks).
```python
import math, numpy as np, pandas as pd
def position_size(equity, risk_frac, entry, stop, multiplier=1.0):
    per_unit = abs(entry - stop) * multiplier
    return 0 if per_unit == 0 else math.floor(equity * risk_frac / per_unit)
```

## 2. R-multiple and expectancy
$$R = \frac{P_{exit} - P_{entry}}{P_{entry} - P_{stop}} \quad(\text{long}) \qquad \mathbb{E}[R] = p\,\overline{W}_R - (1-p)\,\overline{L}_R$$
```python
def r_multiple(entry, exit, stop, side="long"):
    risk = (entry - stop) if side == "long" else (stop - entry)
    pnl = (exit - entry) if side == "long" else (entry - exit)
    return pnl / risk
def expectancy(r_list):
    r = np.asarray(r_list); w, l = r[r > 0], r[r <= 0]
    p = len(w) / len(r)
    return p * (w.mean() if len(w) else 0) + (1 - p) * (l.mean() if len(l) else 0)
```

## 3. Kelly criterion
Binary: $$f^* = p - \frac{1-p}{b}, \quad b = \frac{\overline{W}}{\overline{L}}$$ Continuous (approx.): $$f^* \approx \frac{\mu - r_f}{\sigma^2}$$
```python
def kelly_binary(p, b): return p - (1 - p) / b
def kelly_continuous(mu, sigma, rf=0.0): return (mu - rf) / sigma**2
# Use 0.25-0.5 x Kelly in practice; estimates of p and b are noisy.
```

## 4. Sharpe, Sortino, Calmar
$$S = \frac{\bar r - r_f}{\sigma_r}\sqrt{252} \qquad So = \frac{\bar r - r_f}{\sigma_{down}}\sqrt{252} \qquad Calmar = \frac{CAGR}{|MDD|}$$
```python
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
```

## 5. Maximum drawdown & recovery
$$DD_t = \frac{V_t}{\max_{s\le t} V_s} - 1, \quad MDD = \min_t DD_t, \quad \text{gain to recover} = \frac{1}{1+DD} - 1$$
```python
def drawdown(equity):
    e = pd.Series(equity); return e / e.cummax() - 1
def max_drawdown(equity): return drawdown(equity).min()
def gain_to_recover(dd): return 1 / (1 + dd) - 1   # dd=-0.5 -> 1.0 (100%)
```

## 6. Profit factor, win rate, payoff
$$PF = \frac{\sum \text{gains}}{|\sum \text{losses}|}$$
```python
def profit_factor(pnl):
    pnl = np.asarray(pnl); return pnl[pnl > 0].sum() / abs(pnl[pnl < 0].sum())
```

## 7. Risk of ruin (simulation)
```python
def risk_of_ruin(p, b, f, ruin=-0.5, n_trades=500, sims=20000, seed=0):
    rng = np.random.default_rng(seed); ruined = 0
    for _ in range(sims):
        eq = 1.0
        for win in rng.random(n_trades) < p:
            eq *= (1 + f * b) if win else (1 - f)
            if eq <= 1 + ruin: ruined += 1; break
    return ruined / sims
```

## 8. ATR and ATR stops
$$TR_t = \max(H_t - L_t, |H_t - C_{t-1}|, |L_t - C_{t-1}|), \quad ATR_t = \text{Wilder}(TR, n)$$ Long stop: $P - k\cdot ATR$; short stop: $P + k\cdot ATR$.
```python
def atr(df, n=14):
    h, l, c = df["high"], df["low"], df["close"]
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()
def atr_stop(price, atr_value, k=2.0, side="long"):
    return price - k * atr_value if side == "long" else price + k * atr_value
```

## 9. Value at Risk & CVaR
Parametric: $$VaR_\alpha = -(\mu + z_{\alpha}\sigma) \cdot V$$ Historical: $-$quantile$_\alpha$ of returns. CVaR: mean loss beyond VaR.
```python
from scipy.stats import norm
def var_hist(r, alpha=0.05): return -np.quantile(r, alpha)
def var_param(r, alpha=0.05): r = np.asarray(r); return -(r.mean() + norm.ppf(alpha) * r.std(ddof=1))
def cvar_hist(r, alpha=0.05): r = np.asarray(r); q = np.quantile(r, alpha); return -r[r <= q].mean()
def var_mc(r, alpha=0.05, sims=100000, seed=0):
    r = np.asarray(r); sim = np.random.default_rng(seed).normal(r.mean(), r.std(ddof=1), sims)
    return -np.quantile(sim, alpha)
```

## 10. Volatility: realised, annualised, EWMA
$$\sigma_{ann} = \sigma_{daily}\sqrt{252}, \qquad \sigma^2_t = \lambda\sigma^2_{t-1} + (1-\lambda)r^2_{t-1}$$
```python
def realized_vol(r, window=20): return pd.Series(r).rolling(window).std() * np.sqrt(252)
def ewma_vol(r, lam=0.94):
    r = pd.Series(r); return np.sqrt((r**2).ewm(alpha=1 - lam).mean() * 252)
def vol_target_weight(target_vol, current_vol, max_lev=2.0): return min(target_vol / current_vol, max_lev)
```

## 11. Black-Scholes and Greeks
$$d_1=\frac{\ln(S/K)+(r+\sigma^2/2)T}{\sigma\sqrt T},\ d_2=d_1-\sigma\sqrt T,\ C=SN(d_1)-Ke^{-rT}N(d_2),\ P=Ke^{-rT}N(-d_2)-SN(-d_1)$$
```python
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
```

## 12. Beta, correlation, alpha
$$\beta = \frac{\text{Cov}(r_i, r_m)}{\text{Var}(r_m)}, \qquad \alpha = \bar r_i - [r_f + \beta(\bar r_m - r_f)]$$
```python
def beta(ri, rm): ri, rm = np.asarray(ri), np.asarray(rm); return np.cov(ri, rm)[0, 1] / np.var(rm, ddof=1)
```

## 13. Z-score, half-life (mean reversion)
$$z_t = \frac{x_t - \mu_{t,n}}{\sigma_{t,n}}, \quad \Delta x_t = \lambda x_{t-1} + \epsilon \Rightarrow t_{1/2} = -\frac{\ln 2}{\lambda}$$
```python
def zscore(x, n=20): x = pd.Series(x); return (x - x.rolling(n).mean()) / x.rolling(n).std()
def half_life(spread):
    s = pd.Series(spread).dropna(); lag = s.shift(1).dropna(); d = (s - s.shift(1)).dropna()
    lam = np.polyfit(lag, d, 1)[0]; return -math.log(2) / lam
```

## 14. Indicators (RSI, MACD, Bollinger, VWAP)
```python
def rsi(close, n=14):
    d = close.diff(); up = d.clip(lower=0).ewm(alpha=1/n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)
def macd(close, fast=12, slow=26, signal=9):
    m = close.ewm(span=fast, adjust=False).mean() - close.ewm(span=slow, adjust=False).mean(); s = m.ewm(span=signal, adjust=False).mean()
    return m, s, m - s
def bollinger(close, n=20, k=2): mid = close.rolling(n).mean(); sd = close.rolling(n).std(); return mid - k*sd, mid, mid + k*sd
def vwap(df): tp = (df.high + df.low + df.close) / 3; return (tp * df.volume).cumsum() / df.volume.cumsum()
```

## 15. Deflated Sharpe ratio (overfitting check)
$$DSR = \Phi\!\left(\frac{(\hat S - S_0)\sqrt{T-1}}{\sqrt{1 - \gamma_3 \hat S + \frac{\gamma_4 - 1}{4}\hat S^2}}\right), \quad S_0 = \sqrt{V[\hat S]}\left((1-\gamma)\Phi^{-1}(1-\tfrac1N) + \gamma\Phi^{-1}(1-\tfrac{1}{Ne})\right)$$
(γ ≈ 0.5772 Euler–Mascheroni; N = number of trials; Sharpe in per-period units.)
```python
from scipy.stats import skew, kurtosis
def deflated_sharpe(r, n_trials, sr_var_trials):
    r = np.asarray(r); T = len(r); sr = r.mean() / r.std(ddof=1)
    g3, g4 = skew(r), kurtosis(r, fisher=False); em = 0.5772156649
    sr0 = math.sqrt(sr_var_trials) * ((1 - em) * norm.ppf(1 - 1/n_trials) + em * norm.ppf(1 - 1/(n_trials * math.e)))
    return norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr**2))
```

## 16. Portfolio math
$$\sigma_p = \sqrt{w^\top \Sigma w}, \qquad w_{MV} \propto \Sigma^{-1}\mu, \qquad \text{risk contribution}_i = w_i\frac{(\Sigma w)_i}{\sigma_p}$$
```python
def port_vol(w, cov): w = np.asarray(w); return float(np.sqrt(w @ cov @ w))
def risk_contrib(w, cov): w = np.asarray(w); pv = port_vol(w, cov); return w * (cov @ w) / pv
def inverse_vol_weights(vols): iv = 1 / np.asarray(vols); return iv / iv.sum()
```

## 17. Fees, slippage, breakeven win rate
$$p_{BE} = \frac{1}{1 + b}$$ where b = average win / average loss after costs. Round-trip cost in R: $(\text{commission} + \text{slippage}) / \text{risk per trade}$.

## 18. Compounding & leverage decay
$$\text{CAGR} \approx \mu - \frac{\sigma^2}{2}$$ Leveraged ETF with leverage L: $\mu_L \approx L\mu - \frac{L^2\sigma^2}{2}$ (volatility drag grows with L²).

## 19. Funding & basis annualisation (crypto)
$$\text{APR}_{funding} = f_{8h} \times 3 \times 365, \qquad \text{basis}_{ann} = \left(\frac{F}{S} - 1\right)\frac{365}{d}$$

## 20. Prediction-market edge
$$\text{edge} = q - p, \qquad f^* = \frac{q - p}{1 - p}\ (\text{buying YES at price } p,\ \text{belief } q)$$

All of the Python above, as one tested module: [`examples/python/quant_math.py`](../examples/python/quant_math.py).

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
