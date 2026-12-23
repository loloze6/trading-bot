"""The fill simulator of direction 5: what happens to an order that waits, on one-minute candles. Tests: test_sim.py. Nothing here reads after 2021-12-31.
AN ORDER (one row): decided at the close of minute i; side +1 buy, -1 sell; size (share of the coin's money); lim, its price; valid, minutes it waits; x, the minute at whose close the
  position is due to end; tgt, the price of a limit exit (nan: none); stop, the price of a market protection (nan: none); rest, minutes a limit exit waits at x before the market exit (0: market at once).
RULES (the brief's five)
1. A resting order is filled only when the market trades THROUGH it: beyond by at least one tick (`through` bps: beyond by that much more; `kraken`: by an amount drawn for each order from what Kraken filled in 2022). A touch is not a fill.
2. It is live from minute i + lag (lag 1: the next one). Nothing before is read.
3. Inside a minute the worst order: the entry, then the protection, then the target. A target never fills in the minute of the entry. The protection acts on a touch, at its price, or at the open if the open is worse.
4. If the price is already beyond the limit when the order goes live (the open of that minute), it is a market order: at that open, market cost. The same for a limit exit.
5. Random entries lose about the cost (test_sim.py: on made-up prices that cannot be predicted, and on the real minutes).
- "The best price on our side" (near()): no quotes to 2021, so the last minute's low for a buy, its high for a sale. The last trade itself may be the other side's price: resting there would count the bounce as a fill.
- Minutes without a candle (the exchange stopped): no fill; a market order waits for the next candle's open. A position still held when the coin's candles end (removed from the exchange, or the last day read) is closed at the last price, at market cost.
COSTS: a filled limit 2 bps, any market entry or exit 9.5 bps (all included, what the live bot pays); beside: market at 5 bps + half the coin's spread (depth.jsonl). Funding: fast.py's rates, by the minute; none on file: a long pays the usual rate, a short receives nothing. The way in and the way out are both charged to the trade.
MONEY: equal money a coin over the coins listed since 90 days that day; the day's return on all the money, positions valued at each midnight (UTC). No borrowing as long as a coin's sizes add to 1 at most.
Why this can't leak: the loop walks forward from the decision; every price an order uses is its caller's, known at minute i."""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); CACHE = Path(os.environ.get("STUDY_CACHE", "/root/study_cache")) / "min"
MAKER, MARKET = 2e-4, 9.5e-4; nan = np.nan
def load(c, folder="choose"):
    z = np.load(CACHE / folder / f"{c}.npz"); t = z["t"]; k = [n if n in z.files else {"o": "open", "h": "high", "l": "low", "c": "close", "v": "volume"}[n] for n in "ohlcv"]
    g = np.arange(t[0] - t[0] % 1440, t[-1] + 1); pos = t - g[0]; a = {n: np.full(len(g), nan) for n in "ohlcv"}
    for n, q in zip("ohlcv", k): a[n][pos] = z[q]
    real = np.isfinite(a["c"]) & (a["c"] > 0); cl = pd.Series(np.where(real, a["c"], nan)).ffill().bfill().to_numpy()
    for n in "ohlc": a[n] = np.where(real, a[n], cl)
    a["v"] = np.where(real, a["v"], 0.0); tick = np.zeros(len(g)); tick[pos] = z["tick"] if "tick" in z.files else 0; a["tick"] = pd.Series(np.where(tick > 0, tick, nan)).ffill().bfill().fillna(0).to_numpy()
    n = len(g); nx = np.where(real, np.arange(n), n); a["nxt"] = np.minimum.accumulate(nx[::-1])[::-1]; a["t0"] = int(g[0]); a["first"] = int(np.argmax(real)); a["coin"] = c
    if not folder.startswith("fills"): assert g[-1] < pd.Timestamp("2026-09-01" if folder.startswith("final") else "2022-01-01").timestamp() / 60      # `final`: final.py only, after the study session's yes
    return a
def bars(a, m=60):
    """Closed bars of m minutes: index i of the last minute, and o h l c v. A bar is known at the close of minute i."""
    n = len(a["c"]) // m * m; f = lambda x: x[:n].reshape(-1, m); return {"i": np.arange(m - 1, n, m), "o": f(a["o"])[:, 0], "h": f(a["h"]).max(1), "l": f(a["l"]).min(1), "c": f(a["c"])[:, -1], "v": f(a["v"]).sum(1)}
def near(a, i, side): return np.where(side > 0, np.minimum(a["l"][i], a["c"][i]), np.maximum(a["h"][i], a["c"][i]))
@njit(cache=True)
def _walk(o, h, l, c, tick, nxt, I, side, lim, valid, X, tgt, stop, rest, tin, tout, lag):
    """-> entry minute, price, 1 if maker; exit minute, price, 1 if maker, why (1 target 2 protection 3 due, limit 4 due, market). Entry minute -1: not filled."""
    n, N = len(I), len(c); em = np.full(n, -1); ep = np.full(n, np.nan); ek = np.zeros(n); xm = np.full(n, -1); xp = np.full(n, np.nan); xk = np.zeros(n); why = np.zeros(n)
    for q in range(n):
        s, L = side[q], lim[q]; a = I[q] + lag; end = I[q] + valid[q]
        if a >= N or not np.isfinite(L): continue
        a = nxt[a]
        if a > end or a >= N or a > X[q]: continue
        if s * (L - o[a]) >= max(tick[a], 1e-12): m, p, k = a, o[a], 0.0
        else:
            m = -1; k = 1.0; p = L
            for j in range(a, min(end, X[q], N - 1) + 1):
                g = max(tick[j], L * 1e-9) + L * tin[q]
                if (L - l[j] if s > 0 else h[j] - L) >= g * (1 - 1e-6): m = j; break
            if m < 0: continue
        S, T = stop[q], tgt[q]; j = m; done = False; hasS = np.isfinite(S); hasT = np.isfinite(T)
        while j <= X[q] and j < N:
            if hasS and (l[j] <= S if s > 0 else h[j] >= S):
                w = S if j == m else (min(S, o[j]) if s > 0 else max(S, o[j]))
                if j == m and k == 0.0: w = min(S, o[j]) if s > 0 else max(S, o[j])
                xm[q], xp[q], xk[q], why[q] = j, w, 0.0, 2; done = True; break
            if hasT and j > m:
                g = max(tick[j], T * 1e-9)
                if j == m + 1 and s * (o[j] - T) >= g: xm[q], xp[q], xk[q], why[q] = j, o[j], 0.0, 1; done = True; break
                if (h[j] - T if s > 0 else T - l[j]) >= (g + T * tout[q]) * (1 - 1e-6): xm[q], xp[q], xk[q], why[q] = j, T, 1.0, 1; done = True; break
            j += 1
        if not done:
            y = min(X[q], N - 1); z = y + 1
            if rest[q] > 0 and z < N:
                E = max(h[y], c[y]) if s > 0 else min(l[y], c[y]); u = nxt[z]
                if u < N and u <= y + rest[q]:
                    if s * (o[u] - E) >= max(tick[u], 1e-12): xm[q], xp[q], xk[q], why[q] = u, o[u], 0.0, 3; done = True
                    else:
                        for j in range(u, min(y + rest[q], N - 1) + 1):
                            if hasS and (l[j] <= S if s > 0 else h[j] >= S): xm[q], xp[q], xk[q], why[q] = j, (min(S, o[j]) if s > 0 else max(S, o[j])), 0.0, 2; done = True; break
                            if (h[j] - E if s > 0 else E - l[j]) >= (max(tick[j], E * 1e-9) + E * tout[q]) * (1 - 1e-6): xm[q], xp[q], xk[q], why[q] = j, E, 1.0, 3; done = True; break
                z = y + rest[q] + 1
            if not done:
                z = nxt[z] if z < N else N
                xm[q], xk[q], why[q] = min(z, N - 1), 0.0, 4; xp[q] = o[z] if z < N else c[N - 1]
        em[q], ep[q], ek[q] = m, p, k
    return em, ep, ek, xm, xp, xk, why
def orders(i, side, size, lim, valid, x, tgt=None, stop=None, rest=0):
    n = len(i); f = lambda v: np.broadcast_to(np.asarray(v, float), n).copy(); g = lambda v: np.broadcast_to(np.asarray(v, np.int64), n).copy()
    d = pd.DataFrame({"i": g(i), "side": f(side), "size": f(size), "lim": f(lim), "valid": g(valid), "x": g(x), "tgt": f(nan if tgt is None else tgt), "stop": f(nan if stop is None else stop), "rest": g(rest)}); return d[np.isfinite(d.lim) & (d["size"] > 0) & (d.side != 0)].reset_index(drop=True)
KRAKEN = ((0, 2, 5, 10, 20, 30, 50), (0, .29, .41, .64, .87, .96, 1))      # fills_check.py: how often Kraken Futures filled in 2022, by how far (bps) Binance went beyond the limit
def drawn(a, n):
    """How far beyond (share of the price) each order needs the market to go, drawn so that the shares filled are KRAKEN's. The same draw for the same coin and orders."""
    u = np.random.default_rng([ord(x) for x in a["coin"]]).random((2, n)); return np.interp(u, KRAKEN[1], KRAKEN[0]) * 1e-4
def walk(a, O, through=0.0, lag=1):
    tin, tout = drawn(a, len(O)) if through == "kraken" else np.full((2, len(O)), float(through))
    r = _walk(a["o"], a["h"], a["l"], a["c"], a["tick"], a["nxt"], O.i.to_numpy(), O.side.to_numpy(), O.lim.to_numpy(), O.valid.to_numpy(), O.x.to_numpy(), O.tgt.to_numpy(), O.stop.to_numpy(), O.rest.to_numpy(), tin, tout, lag)
    O = O.copy()
    for k, v in zip(("em", "ep", "ek", "xm", "xp", "xk", "why"), r): O[k] = v
    O["g"] = O.side * (O.xp / O.ep - 1); O["fee"] = np.where(O.ek > 0, MAKER, MARKET) + np.where(O.xk > 0, MAKER, MARKET) * O.xp / O.ep
    O["mkt"] = (O.ek == 0) * 1.0 + (O.xk == 0) * 1.0; O["paper"] = O.side * (a["o"][np.minimum(a["nxt"][np.minimum(O.x + 1, len(a["c"]) - 1)], len(a["c"]) - 1)] / a["c"][O.i] - 1); jump = O.paper.abs() > 3; O.loc[jump, "paper"] = 0.0   # a coin exchanged for a new one, 1 for 1,000: not a gain (none was ever in a filled order)
    # paper: entered at the decision's price, out when due: what a missed order would have made, before costs
    return O
@njit(cache=True)
def _days(c, em, ep, xm, xp, side, size, fe, fx, FL, FS, D):
    g = np.zeros(D); f = np.zeros(D); u = np.zeros(D); w = np.zeros(D); t = np.zeros(D)
    for q in range(len(em)):
        if em[q] < 0: continue
        d = em[q] // 1440; z = xm[q] // 1440; p = ep[q]; m = em[q]; f[d] += size[q] * fe[q]; f[z] += size[q] * fx[q] * xp[q] / ep[q]; t[d] += size[q]; t[z] += size[q]
        while True:
            last = d == z; e = xp[q] if last else c[(d + 1) * 1440 - 1]; n = (xm[q] if last else (d + 1) * 1440) - m
            g[d] += size[q] * side[q] * (e - p) / ep[q]; u[d] += size[q] * (FL[d] if side[q] > 0 else -FS[d]) * n / 1440; w[d] += size[q] * n / 1440
            if last: break
            p = e; d += 1; m = d * 1440
    return g, f, u, w, t
def days(a, O, F=None, market=MARKET, maker=MAKER):
    """The coin's days: gain before costs, fees, funding paid, money at work, money traded (shares of the coin's money)."""
    k = O[O.em >= 0]; D = len(a["c"]) // 1440 + 1; ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(D), unit="D")
    F = np.full(D, nan) if F is None else F.reindex(ix).to_numpy(float); FL, FS = np.where(np.isnan(F), .000237, F), np.nan_to_num(F); fe, fx = (np.where(k[q] > 0, maker, market) for q in ("ek", "xk"))
    r = _days(a["c"], *(k[q].to_numpy() for q in ("em", "ep", "xm", "xp", "side", "size")), fe, fx, FL, FS, D); return pd.DataFrame(dict(zip(("gross", "fee", "fund", "work", "traded"), r)), index=ix)
