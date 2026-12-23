"""The other side of a stop: buy a coin that has just fallen by 1 or 2 usual daily ranges, sell it a few hours later.
  VENV_PYTHON buy_the_stops.py test | run      -> buy_the_stops.json, buy_the_stops_daily.csv.gz
WHY: after_a_stop.py measured that a stop sells just before the price comes back: after a fall of 1 ATR below a random entry the next hour gives +74 bps, the next 4 hours +94; after 2 ATR +190 and
+288 (days 2018-09 to 2021; a rise does not come back). Who pays: holders whose stops or borrowed positions are closed at any price, all at once.
RULES, written before any result of this file (2026-12-24, 00:17 Paris: commit 6033c9f4b1f):
- LEVEL: the highest price of the last 24 finished hours, less X ATR (average true range of the 20 days finished before). X = 1 or 2.
- IN: `minutes`: the price touches the level; the order is seen at that minute's end and filled one full minute later (the open of the second minute after). `hours`: the first hourly close at or
  under the level, filled at that close by fast.py, the 24 hours counted to that close. A new entry needs the price to have come back above the level first. Longs only.
- OUT: after 4 or 24 hours. No stop, no target. Size: the coin's equal share, no borrowing. 9.5 bps each way, funding.
- 2 levels x 2 durations x 2 ways of watching = 8 variants. THE COUNT: 19 before, these 8, and the 24 cells of after_a_stop.py they were picked from (2 depths, 6 horizons, 2 sides) = 51: the bar is
  **t 3.3**.
- PASSES if: t at least 3.3 after costs; one hour later (every fill) still above 0; Sharpe above 0 in at least 3 of the years 2018 to 2021. For `hours`, judged by fast.py on its own panel (Kraken),
  and it must earn on Binance's candles too. For `minutes`, on Binance's minutes (sim.py's accounts).
- Shown beside: without its 5 best days; what is left once holding the coins is taken out; at double cost; beside the bot; the worst day (12 March 2020 is in these years).
- Expected: `minutes`, 2 ATR, 4 hours: t 2.5 to 4, few days of trading, and most of the gain in 2020 and 2021; `hours`: weaker, 1 ATR nearly eaten by the cost.
- Overlap: direction 3 (general panics) and direction 5 (a fall bought at a level) work beside this; told to the study session.
Why this can't leak: the highest price and the ATR are of finished hours and days; the entry is after the minute (or hour) that shows the fall; `test` changes the future and no earlier fill moves."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numba as nb, numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE), str(HERE.parent / "scales/share")]
CASES = [(x, h) for x in (1, 2) for h in (4, 24)]
@nb.njit(cache=True)
def buys(O, L, C, lev, hold, first):
    M, F, Q = [0], [0.0], [0.0]; M.pop(); F.pop(); Q.pop(); n = len(O); armed = False; until = 0
    for j in range(first, n - 3):
        v = lev[j // 60]
        if np.isnan(v): continue
        if j >= until and armed and L[j] <= v:
            until = min(j + 2 + hold, n - 1); M.append(j + 2); F.append(O[j + 2]); Q.append(1.0); M.append(until); F.append(O[until]); Q.append(0.0); armed = False
        elif L[j] <= v: armed = False
        elif C[j] > v: armed = True
    return np.array(M, dtype=np.int64), np.array(F), np.array(Q)
def level(H, V, x): h = pd.Series(np.fmax.reduceat(H, np.arange(0, len(H), 60))).rolling(24, min_periods=24).max().shift(1).to_numpy(); return h * (1 - x * np.repeat(V, 24))
def one(c):
    import sim, minutes as mi
    A = mi.load(c)
    if A is None: return None
    O, H, L, V = sim.coin(c); C = np.array(A[:, 3]); first = int(np.flatnonzero(~np.isnan(O))[0]) + 90 * 1440
    return c, first // 1440, {(x, h): {l: sim.account(buys(O, L, C, level(H, V, x), h * 60, first), c, l) for l in (0, 60)} for x, h in CASES}, O[::1440]
def hourly(px, x, h, look=24, days=20):
    """the position in fast.py's form: 1 from the hourly close that shows the fall, for h hours"""
    H, L, C = px["high"], px["low"], px["close"]; d = pd.DataFrame({"h": 0}, index=C.index); hi, lo, cl = H.resample("D").max(), L.resample("D").min(), C.resample("D").last(); p = cl.shift(1)
    tr = (np.maximum(hi, p) - np.minimum(lo, p)) / p; V = tr.rolling(days, min_periods=days).mean().shift(1).reindex(C.index.normalize()).set_axis(C.index); lev = H.rolling(look, min_periods=look * 5 // 6).max() * (1 - x * V); under = (C <= lev) & lev.notna(); go = (under & ~under.shift(1, fill_value=False)).to_numpy()
    pos = np.zeros(go.shape)
    for j in range(go.shape[1]):
        end = -1
        for i in np.flatnonzero(go[:, j]):
            if i >= end: pos[i:i + h, j] = 1; end = i + h
    return pd.DataFrame(pos, C.index, C.columns)
def run():
    import sim, fast, candles
    with ProcessPoolExecutor(4) as ex: R = [r for r in ex.map(one, fast.COINS) if r]
    F = sim.funds([r[0] for r in R]).T; live = sum((np.arange(sim.DAYS) >= r[1]).astype(float) for r in R); on = live > 0; idx = sim.DAY[on]; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; hold = pd.Series(sum(np.where(np.arange(sim.DAYS) >= r[1], np.nan_to_num(np.r_[r[3][1:] / r[3][:-1] - 1, 0]), 0) for r in R)[on] / live[on], idx)
    sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2); t = lambda x: round(float(x.mean() / x.std() * len(x) ** .5), 2); out, D = {}, {}
    for k in CASES:
        N = {}
        for l in (0, 60): x = sum(r[2][k][l][0] * np.array([1, -fast.COST, 0]) + np.c_[np.zeros((sim.DAYS, 2)), -sim.paid(r[2][k][l][0][:, 2], f)] for r, f in zip(R, F)); N[l] = pd.Series(x.sum(axis=1)[on] / live[on], idx); N[l, "x2"] = pd.Series((x.sum(axis=1) + x[:, 1])[on] / live[on], idx)
        d = N[0]; T = np.concatenate([r[2][k][0][1] for r in R]); v = T[:, 1]; w = v > 0; b = np.polyfit(hold, d, 1)[0]; Z = pd.concat([bot, d], axis=1).dropna(); q = (Z / Z.rolling(90, min_periods=60).std().shift(1).replace(0, np.nan)).dropna(); y = {int(a): sh(g) for a, g in d.groupby(d.index.year) if g.std() > 0 and len(g) > 30}; days = len(np.unique(T[:, 3] // 1440))
        o = {"t": t(d), "sharpe": sh(d), "by year": y, "an hour late: sharpe": sh(N[60]), "sharpe at double cost": sh(N[0, "x2"]), "t without its 5 best days": t(d.drop(d.nlargest(5).index)), "holding the coins taken out: t": t(d - b * hold), "a day, % of the account": round(100 * float(d.mean()), 4), "worst day, %": [round(100 * float(d.min()), 1), str(d.idxmin().date())], "trades": len(T), "days with an entry": days,
             "won after costs, of 100": round(100 * float(w.mean()), 1), "average win / average loss": round(float(v[w].mean() / -v[~w].mean()), 2), "gain a trade after costs, bps": round(1e4 * float(v.mean()), 1), "beside the bot": {"correlation": round(float(Z.corr().iloc[0, 1]), 2), "bot": sh(q.iloc[:, 0]), "with a quarter of the risk in it": sh(.75 * q.iloc[:, 0] + .25 * q.iloc[:, 1])}}
        o["passes"] = bool(o["t"] >= 3.3 and o["an hour late: sharpe"] > 0 and sum(y.get(a, 0) > 0 for a in range(2018, 2022)) >= 3); n = f"minutes, {k[0]} ATR, {k[1]} h"; out[n] = o; D[n] = d
    print(pd.DataFrame(out).to_string()); K, B = fast.panel("1h"), candles.panel("1h"); rows = {}
    for x, h in CASES:
        n = f"hours, {x} ATR, {h} h"; a, b = (fast.judge(hourly(p, x, h), p, n, save=False, verbose=False) for p in (K, B)); out[n] = {"Kraken": a, "Binance": b}; g = a["as decided"]
        out[n]["passes"] = bool(g["t"] >= 3.3 and a["1 bar late"]["sharpe"] > 0 and b["as decided"]["sharpe"] > 0 and sum(g["sharpe by year"].get(q, 0) > 0 for q in range(2018, 2022)) >= 3)
        for lab, z in (("Kraken", a), ("Binance", b)): m = z["as decided"]; rows[f"{n}, {lab}"] = {"t": m["t"], "sharpe": m["sharpe"], "years": str(list(m["sharpe by year"].values())), "late": z["1 bar late"]["sharpe"], "double cost": m["at double cost, sharpe"], "after costs, bps": m["after costs"], "won": m["won after costs, of 100"], "win/loss": m["average win / average loss, after costs"], "a day": m["trades a day"], "beside": str(m.get("beside the bot")), "passes": out[n]["passes"]}
    print(pd.DataFrame(rows).T.to_string()); (HERE / "buy_the_stops.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame(D).to_csv(HERE / "buy_the_stops_daily.csv.gz", float_format="%.6g")
def test():
    import sim, minutes as mi, fast
    A = np.array(mi.load("ETH")); V = sim.atr(A); f = 130 * 1440; go = lambda Z, V: buys(Z[:, 0], Z[:, 2], Z[:, 3], level(Z[:, 1], V, 1), 240, f); a = go(A, V); cut = 1000 * 1440; Z = A.copy(); Z[cut:] *= .7; b = go(Z, sim.atr(Z)); k, m = a[0] < cut - 5, b[0] < cut - 5; assert k.sum() == m.sum() and all(np.array_equal(p[k], q[m]) for p, q in zip(a, b)); print("minutes: the future changed,", k.sum(), "fills before it do not move")
    px = fast.panel("1h"); p = hourly(px, 1, 4); cut = 30000; q2 = {n: (v.copy() if isinstance(v, pd.DataFrame) else v) for n, v in px.items()}
    for n in ("open", "high", "low", "close"): q2[n].iloc[cut:] *= .7
    assert np.array_equal(p.to_numpy()[:cut], hourly(q2, 1, 4).to_numpy()[:cut]); print("hours: the same")
    G = []
    for i, c in enumerate(("BTC", "ETH", "LTC", "ADA", "XRP", "TRX")):
        A = np.array(mi.load(c)); V = sim.atr(A); s = np.flatnonzero(~np.isnan(V))[0] * 1440; A[:s] = np.nan
        for q in range(4): o, h, l = sim._forget(*A.T, 20000 + 10 * i + q); cl = np.r_[o[1:], o[-1]]; ev = buys(o, l, cl, level(h, V, 1), 240, s + 1440); d, T = sim.account(ev, (o, h, l, V)); G.append(pd.Series(T[:, 0]).groupby(T[:, 3] // 1440).sum()); 
    g = pd.concat(G); t = float(g.mean() / g.std() * len(g) ** .5); print(f"prices without memory: {len(g)} days, t {t:.1f} before costs"); assert abs(t) < 2.9
if __name__ == "__main__": {"test": test, "run": run}[sys.argv[1]]()
