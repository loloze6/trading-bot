"""Stop orders and breaks on one-minute candles: the fills, the costs, the measures. Shared by every script of this folder.
  VENV_PYTHON orders.py test
sim(...)    one coin. At each placement (a minute's index i, known from the minutes before i) two levels wait, `up` and `dn`, for `valid` minutes. The one touched first is the entry.
            way +1 = follow the break (long at up, short at dn); way -1 = bet against it (short at up, long at dn). One position a coin: a placement made while one is open is skipped.
FILLS       - a touched level is a MARKET order sent then: filled at the WORSE, for us, of the level and the next minute's open (and of the minute's own open when it jumped over a stop). Same for the protection.
            - both levels touched in one minute: the worst order of events. Following: in at one, out at the other, at once. Against: the side that closes the minute worse.
            - in the entry's own minute the protection counts as touched whenever that minute went that far.
            - protection: following, the opposite level; against, `far` times the level's distance from the centre. Then out at the open, `hold` minutes after the entry, or at the minute `until` if it comes first (0: none).
            - rest=X (against only): the entry is an order resting at the level, filled AT it, and only if the price goes beyond by X (0.0002 = 2 bps). The caller charges its own fee.
            - late=N: the entry and every exit are done N minutes after their moment, at that minute's open; nothing protects meanwhile.
            - a missing minute trades nothing: the next one that exists is used.
judge(...)  the measures of fast.py on these trades: equal money a coin over the coins open that day, 9.5 bps on every dollar traded, funding by the hour held. The position keeps its entry size.
flip(...)   the same minutes with each one's way drawn at random: the size of the moves and its clusters stay, any tie between one move and the next goes. Every rule must there lose its costs.
Why this can't leak: a placement at minute i uses levels computed from minutes before i, and fills from minute i on."""
import json, sys
from pathlib import Path
import numba as nb, numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "scales/share")]
import fast
cs = fast.cs
@nb.njit(cache=True)
def _next(o, i):
    while i < len(o) and np.isnan(o[i]): i += 1
    return i
@nb.njit(cache=True)
def _fill(o, m, level, buy, late, stop):
    """price and minute of a market order sent when `level` is touched in minute m"""
    j = _next(o, m + max(late, 1))
    if j >= len(o): return np.nan, j
    if late: return o[j], j
    g = o[m] if stop else level                          # a stop order jumped over by the minute's open
    p = max(level, g, o[j]) if buy else min(level, g, o[j]); return p, m
@nb.njit(cache=True)
def sim(o, h, l, c, at, up, dn, centre, valid, hold, way, far, late, day0, days, cost, until, rest=0.):
    """trades: entry minute, exit minute, side, entry, exit, level, how it ended (0 time, 1 protection, 2 both in one minute); and gain before costs, costs by day"""
    n = len(o); T = np.empty((len(at), 7)); k = 0; free = 0; G = np.zeros(days); K = np.zeros(days)
    for q in range(len(at)):
        i = at[q]
        if i < free or i >= n or np.isnan(up[q]): continue
        side = 0; both = False; m = i
        while m < min(i + valid, n):
            if not np.isnan(o[m]):
                a, b = h[m] >= up[q] * (1 + rest), l[m] <= dn[q] * (1 - rest)
                if a and b:
                    both = True; side = way if way > 0 else (-1 if c[m] > centre[q] else 1); level = up[q] if side * way > 0 else dn[q]; break
                if a: side = way; level = up[q]; break
                if b: side = -way; level = dn[q]; break
            m += 1
        if side == 0: continue
        e, em = (level, m) if rest > 0 else _fill(o, m, level, side > 0, late, way > 0)
        if np.isnan(e): continue
        if way > 0: stop = dn[q] if level == up[q] else up[q]
        else: stop = centre[q] + far * (level - centre[q])
        end = min(em + hold, until[q]) if until[q] > 0 else em + hold; how = 0; x = np.nan; xm = -1; j = em
        while j < min(end, n):
            if not np.isnan(o[j]) and ((l[j] <= stop) if side > 0 else (h[j] >= stop)):
                x, xm = _fill(o, j, stop, side < 0, late, True); how = 2 if (both and j == m) else 1; break
            j += 1
        if xm < 0: xm = _next(o, end + late); x = o[xm] if xm < n else np.nan
        if np.isnan(x):                                  # the data ends: out at its last close
            xm = n - 1
            while np.isnan(c[xm]): xm -= 1
            x = c[xm]
        d1, d2 = (em + day0) // 1440, (xm + day0) // 1440; last = e
        for d in range(d1, d2):                          # marked at each midnight
            z = (d + 1) * 1440 - day0 - 1
            while z > em and np.isnan(c[z]): z -= 1
            if z > em: G[d] += side * (c[z] - last) / e; last = c[z]
        G[d2] += side * (x - last) / e; K[d1] += cost; K[d2] += cost * x / e
        T[k] = np.array([em, xm, side, e, x, level, how], dtype=np.float64); k += 1; free = xm + 1
    return T[:k], G, K
def flip(M, seed):
    o, h, l, c = (np.log(M[k]) for k in ("open", "high", "low", "close")); ok = ~np.isnan(c); o, h, l, c = o[ok], h[ok], l[ok], c[ok]; p = np.r_[o[0], c[:-1]]; s = np.random.default_rng(seed).choice([-1., 1.], len(c))
    q = p[0] + np.r_[0, np.cumsum(s * (c - p))][:-1]; a, b = q + s * (h - p), q + s * (l - p); out = {}
    for k, v in (("open", q + s * (o - p)), ("high", np.maximum(a, b)), ("low", np.minimum(a, b)), ("close", q + s * (c - p))): z = np.full(len(ok), np.nan); z[ok] = np.exp(v); out[k] = z
    return out
def judge(R, live, name, extra=None):
    """R: coin -> (first minute, trades, gain by day, costs by day, first day); live: frame day x coin, True where the coin could be bet on that day"""
    n = live.sum(axis=1).replace(0, np.nan); idx = live.index; g, c, f, T = {}, {}, {}, []
    F = cs.funding(pd.date_range(idx[0], idx[-1]), list(live.columns)).fillna(.000237); F.index.name = None
    for x, (t0, t, G, K, d0) in R.items():
        di = pd.date_range(d0, periods=len(G)); g[x] = pd.Series(G, di); c[x] = pd.Series(K, di)
        if not len(t): continue
        a = pd.DataFrame(t, columns=["em", "xm", "side", "entry", "exit", "level", "how"]); a["coin"] = x; a["t"] = t0 + pd.to_timedelta(a.em, unit="min"); a["g"] = a.side * (a.exit / a.entry - 1); a["slip"] = a.side * (a.entry / a.level - 1)
        a["hours"] = (a.xm - a.em) / 60; a["fund"] = a.side * F[x].reindex(a.t.dt.normalize()).to_numpy() * a.hours / 24; a["cost"] = fast.COST * (1 + a.exit / a.entry); a["net"] = a.g - a.cost - a.fund; T.append(a)
        f[x] = a.groupby(a.t.dt.normalize()).fund.sum()
    if not T: return {"name": name, "no trade": True}, None, None
    T = pd.concat(T, ignore_index=True); z = lambda v: pd.DataFrame(v).reindex(idx).fillna(0).sum(axis=1).div(n).fillna(0); G, K, U = z(g), z(c), z(f); d = G - K - U; e = (1 + d).cumprod(); sh = fast.sh; tt = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2)
    big = T.g.abs() >= T.g.abs().quantile(.8); w, lo = T.net[T.net > 0], T.net[T.net <= 0]; m = d + K * (1 - fast.MAKER / fast.COST)
    out = {"name": name, "trades": len(T), "trades a day": round(len(T) / len(d), 2), "sharpe": sh(d), "t": tt(d), "sharpe before costs": sh(G), "a day, % of the account": round(100 * d.mean(), 4), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1), "right, of 100": round(100 * float((T.g > 0).mean()), 1),
           "right on the 20 % largest": round(100 * float((T.g > 0)[big].mean()), 1), "gain a trade before costs, bps": round(1e4 * T.g.mean(), 1), "after costs": round(1e4 * T.net.mean(), 1), "lost to the fill, bps": round(1e4 * T.slip.mean(), 1), "average win / average loss, after costs": round(float(w.mean() / -lo.mean()), 2) if len(w) and len(lo) else None,
           "won after costs, of 100": round(100 * len(w) / len(T), 1), "hours held": round(T.hours.mean(), 1), "stopped, of 100": round(100 * float((T.how > 0).mean()), 1), "sharpe by year": {int(y): sh(v) for y, v in d.groupby(d.index.year)}, "at double cost, sharpe": sh(d - K), "longs, shorts: after costs, bps": [round(1e4 * float(T.net[T.side == s].mean()), 1) for s in (1, -1)],
           "at the maker cost, ONLY IF FILLED": sh(m)}
    bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; y = pd.concat({"bot": bot, "x": d}, axis=1).dropna()
    if len(y) > 200: u = (y / y.rolling(90, min_periods=60).std().shift(1).replace(0, np.nan)).dropna(); out["beside the bot"] = {"correlation, 7 days": round(float(y.resample("7D").sum().corr().iloc[0, 1]), 2), "bot": sh(u.bot), "with a quarter of the risk in it": sh(.75 * u.bot + .25 * u.x)}
    return {**out, **(extra or {})}, d, T
def test():
    f = lambda *r: tuple(np.array(x, float) for x in zip(*r)); one = lambda B, up, dn, way, valid=10, hold=3, far=2., late=0: sim(*B, np.array([1]), np.array([up]), np.array([dn]), np.array([(up + dn) / 2]), valid, hold, way, far, late, 0, 1, 0., np.array([0]))[0]
    q = (100, 100, 100, 100); B = f(q, q, (100, 103, 100, 102), (102.5, 104, 102, 103), (103, 103, 103, 103), (105, 105, 105, 105), (105, 105, 105, 105), (105, 105, 105, 105))
    t = one(B, 101., 99., 1); assert t[0, :6].tolist() == [2, 5, 1, 102.5, 105, 101], t                 # filled at the next minute's price, worse than the level; out at the open 3 minutes later
    t = one(B, 101., 99., -1, far=9.); assert t[0, 2:5].tolist() == [-1, 101, 105], t                 # against: sold at the level, the next price was better, not granted
    t = one(B, 101., 99., -1, far=3.); assert t[0, 6] == 1 and t[0, 4] == 103, t                      # protection at 103 touched in the entry's minute counts
    t = one(B, 101., 99., 1, late=2); assert t[0, 3] == 103 and t[0, 0] == 4, t
    r = sim(*B, np.array([1]), np.array([102.99]), np.array([99.]), np.array([101.]), 1 + 1, 3, -1, 99., 0, 0, 1, 0., np.array([0]), 2e-4)[0]; assert len(r) == 0, r; r = sim(*B, np.array([1]), np.array([102.9]), np.array([99.]), np.array([101.]), 2, 3, -1, 99., 0, 0, 1, 0., np.array([0]), 2e-4)[0]; assert r[0, 2:5].tolist() == [-1, 102.9, 105], r   # resting: 103 is not 2 bps beyond 102.99; it is beyond 102.9
    X = f(q, q, (100, 102, 98, 101), (99, 99, 99, 99), q, q, q); t = one(X, 101., 99., 1); assert t[0, 6] == 2 and t[0, 3] == 101 and t[0, 4] == 99, t   # both in one minute: in and out, the full loss
    Y = f(q, (90, 90, 90, 90), q, q, q, q, q); t = one(Y, 101., 99., 1); assert t[0, 3] == 90 and t[0, 2] == -1, t     # already beyond when placed
    N = f(q, q, (100, 101, 100, 101), (np.nan,) * 4, (108, 108, 108, 108), (108, 108, 108, 108), (108, 108, 108, 108)); t = one(N, 101., 99., 1); assert t[0, 3] == 108, t   # a missing minute: the next one that exists
    assert len(one(B, 200., 1., 1)) == 0; print("fills by hand: ok")
    px = fast.panel("1h", coins=["BTC", "ETH"]); C = px["close"]["2018":"2019"]; p2 = {**px, "close": C}; on = pd.Series((np.arange(len(C)) // 24) % 3 == 0, C.index); pos = pd.DataFrame({x: on * 1. for x in C}); R = {}   # long one day in three, on the closes of the hours
    for x in C:
        v = np.repeat(C[x].ffill().bfill().to_numpy(), 60); at = np.flatnonzero(on & ~on.shift(1, fill_value=False)); at = at * 60; big = np.full(len(at), .5)   # every "minute" of an hour holds its close, so a fill inside it is that close
        T, G, K = sim(v, v, v, v, at, big, big * 0, big, 1, 1440, 1, 2., 0, 0, len(v) // 1440, fast.COST, at * 0); R[x] = (C.index[0], T, G, K, C.index[0])
    days = pd.date_range(C.index[0], periods=len(C) // 24); mine, d, _ = judge(R, pd.DataFrame(True, days, list(C)), "x"); his = fast.judge(pos, p2, "x", save=False, verbose=False)["as decided"]
    print("long one day in three, fast.py | here:", *[(k, his[a], mine[k]) for k, a in (("sharpe", "sharpe"), ("t", "t"), ("a day, % of the account", "a day, % of the account"), ("gain a trade before costs, bps", "gain a trade before costs, bps of its size"), ("after costs", "after costs"))])
    h, r, g, c, u, t, n = fast.run(pos, p2); e = ((g - c - u).sum(axis=1) / n).resample("D").sum(); k = d.corr(e); print("same days, correlation", round(k, 4)); assert k > .99 and abs(his["sharpe"] - mine["sharpe"]) < .15      # fast.py keeps the size constant hour by hour, here it is set at the entry
if __name__ == "__main__": test()
