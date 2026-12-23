"""Checker C, candidate 1 rebuilt from the words, from one-minute candles. No code of the authors read or imported.
Choices the words leave open, taken before any result: usual move = standard deviation of the last 720 hourly returns; equal share = 1 / the coins
with 30 days of candles that day; a price already under the order at its first minute fills AT THE ORDER'S PRICE (the worse); the exit can be hit
only from the minute after the entry; the time limit sells at the open of the minute 4 h after the decision (no trade: the last price known).
Why this can't leak: the order's price uses candles closed before the hour; fills are looked for from the hour's first minute on."""
import numpy as np, pandas as pd, numba as nb, os
D = "/root/m1/"; END = np.datetime64("2022-01-01").astype("datetime64[m]").astype(int)
FIRST = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE".split()
MAKER, TAKER = 2e-4, 9.5e-4
def grid(pair):
    """Every minute from the pair's first to its last: o h l c v tick; a minute with no candle: traded nothing (h=-inf, l=inf), c = the last."""
    ps = [pair] if pair != "BCHUSDT" else ["BCHABCUSDT", "BCHUSDT"]; z = [np.load(D + p + ".npz") for p in ps]
    t = np.concatenate([q["t"] for q in z]); _, i = np.unique(t, return_index=True); t = t[i]; a = (t[0] + 59) // 60 * 60; n = min(t[-1] + 1, END) - a; ok = (t >= a) & (t < END); j = t[ok] - a
    g = {}
    for k in "ohlcv": 
        x = np.concatenate([q[k] for q in z])[i][ok]; y = np.full(n, {"h": -np.inf, "l": np.inf, "v": 0.0}.get(k, np.nan)); y[j] = x; g[k] = y
    tk = np.concatenate([q["tick"] for q in z])[i][ok]; y = np.full(n, np.nan); y[j] = tk; g["tick"] = pd.Series(y).ffill().to_numpy()
    g["c"] = pd.Series(g["c"]).ffill().to_numpy(); g["o"] = np.where(np.isnan(g["o"]), g["c"], g["o"]); g["t0"] = a
    return g
def usual(g, days=30):
    hc = g["c"][59::60]; r = np.full(len(hc), np.nan); r[1:] = hc[1:] / hc[:-1] - 1
    return hc, pd.Series(r).rolling(days * 24).std().to_numpy()
@nb.njit(cache=True)
def lots(o, h, l, c, tick, hc, s, k, half, hold, wait, strict, late, gapfill, same):
    out = []; n = len(c)
    for i in range(len(hc)):
        H = (i + 1 + late) * 60                      # the decision's minute; late: the price of an hour earlier
        if not (s[i] > 0) or H + 1 >= n: continue
        tk = tick[H - 1]; C = hc[i]; P = np.floor(C * (1 - k * s[i]) / tk + 1e-6) * tk
        if P <= 0: continue
        need = P * (1 - strict) if strict > 0 else P - tk
        e = -1
        for m in range(H, min(H + wait, n)):
            if l[m] <= need * (1 + 1e-12): e = m; break
        if e < 0: continue
        E = P
        if gapfill == 1 and o[e] < P: E = o[e]       # a kinder reading, shown only
        T = np.ceil((P + half * (C - P)) / tk - 1e-6) * tk; needx = T * (1 + strict) if strict > 0 else T + tk
        x = -1; end = min(H + hold * 60, n - 1); kind = 0
        for m in range(e + (0 if same else 1), end):
            if h[m] >= needx * (1 - 1e-12): x = m; kind = 1; break
        if x < 0: x = end; X = o[end]
        else: X = T
        lo = E
        for m in range(e, x + 1): lo = min(lo, l[m])
        out.append((float(i), float(e), float(x), C, E, X, float(kind), lo / E - 1, 1.0 if o[e] < P else 0.0, 1.0 if end == n - 1 else 0.0))
    return out
COL = "i e x C E X target worst gap last".split()
def trades(pairs, G, k=4, half=.5, hold=4, wait=60, strict=0., late=0, gapfill=0, same=False):
    r = []
    for p in pairs:
        g = G[p]; hc, s = g["u"]; q = lots(g["o"], g["h"], g["l"], g["c"], g["tick"], hc, s, k, half, hold, wait, strict, late, gapfill, same)
        if q: d = pd.DataFrame(q, columns=COL); d["pair"] = p; d["te"] = g["t0"] + d.e.astype(int); d["tx"] = g["t0"] + d.x.astype(int); r.append(d)
    return pd.concat(r, ignore_index=True)
_F = None
def fund():
    global _F
    if _F is None:
        d = pd.read_pickle(D + "funding.pkl"); _F = {p: (((x.t + 1) // 60 * 60).to_numpy(), x.rate.to_numpy()) for p, x in d.sort_values("t").groupby("pair")}
    return _F
def funding_paid(p, a, b):
    """A long pays every 8 hours crossed: Binance's rate where the perpetual exists, else 0.01 %."""
    f = fund().get(p); first = f[0][0] if f else np.inf; s = 0.
    for m in range((a // 480 + 1) * 480, b + 1, 480):
        if m < first: s += 1e-4
        else: j = np.searchsorted(f[0], m); s += f[1][j] if j < len(f[0]) and f[0][j] == m else 1e-4
    return s
def daily(T, G, pairs, fees=(MAKER, TAKER), part=4, n_fixed=None, weight=None):
    """Each day's gain on the whole account; a lot open at midnight is valued at the last close."""
    a0 = min(G[p]["t0"] + 721 * 60 for p in pairs) // 1440; days = np.arange(a0, END // 1440)
    if n_fixed: N = np.full(len(days), float(n_fixed))
    else: N = np.sum([(days >= (G[p]["t0"] + 720 * 60) // 1440) & (days <= (G[p]["t0"] + len(G[p]["c"])) // 1440) for p in pairs], axis=0).astype(float)
    y = np.zeros(len(days)); F = np.array([funding_paid(*q) for q in zip(T.pair, T.te, T.tx)])
    net = T.X.to_numpy() / T.E.to_numpy() - 1 - fees[0] - np.where(T.target == 1, fees[0], fees[1]) - F; w = 1 / part / N[T.te // 1440 - a0]
    if weight is not None: w = w * weight
    for p, te, tx, E, r, q in zip(T.pair, T.te, T.tx, T.E, net, w):
        d1, d2 = te // 1440 - a0, min(tx // 1440 - a0, len(y) - 1); prev = 0.
        for d in range(d1, d2): v = G[p]["c"][(d + a0 + 1) * 1440 - 1 - G[p]["t0"]] / E - 1; y[d] += q * (v - prev); prev = v
        y[d2] += q * (r - prev)
    return pd.Series(y, pd.to_datetime(days, unit="D")), net, w
def sh(y): return y.mean() / y.std() * np.sqrt(365)
def tt(y): return y.mean() / y.std() * np.sqrt(len(y))
def load(pairs):
    G = {}
    for p in pairs: G[p] = grid(p); G[p]["u"] = usual(G[p])
    return G
def line(y, net, T): return f"t {tt(y):5.2f}  Sharpe {sh(y):5.2f}  lots {len(T):5d}  a day {len(T)/len(y):4.2f}  right {100*(net>0).mean():4.1f}  bps {1e4*net.mean():6.1f}  years " + " ".join(f"{sh(y[str(a)]):.1f}" for a in range(2018, 2022)) + f"  year gain {100*y.mean()*365:.1f} %  worst day {100*y.min():.1f} %"
if __name__ == "__main__":
    P = [c + "USDT" for c in FIRST]; G = load(P)
    for name, a in {"a tick": {}, "20 bps": dict(strict=.002)}.items():
        for l in (0, 1):
            T = trades(P, G, late=l, **a); y, net, w = daily(T, G, P); print(f"{name:7s} late {l}h", line(y, net, T), flush=True)
            if l == 0: T.assign(net=net, w=w).to_pickle(D + f"T_{'tick' if name=='a tick' else 'bps20'}.pkl"); y.to_pickle(D + f"y_{'tick' if name=='a tick' else 'bps20'}.pkl")
