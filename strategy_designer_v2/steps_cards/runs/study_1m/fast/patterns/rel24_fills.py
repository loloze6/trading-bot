"""rel24 with orders that wait: does it pay on the orders really filled? (asked by the study session). Written and committed BEFORE any result (2026-12-24).
  STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore patterns/rel24_fills.py test | run        (first: scales/unseen_coins.py fetch, fetch_members.py)
WHY: rel24 (shapes4.py) earns 9.1 bps a dollar traded, 9.5 are paid at market, 2 by a filled limit order; and it is as good one hour late, so its orders can wait.
THE BOOK: rel24's position, not one number changed (E from our coins' past, shapes2.py), on the 25 coins most traded at the time (at_the_time.py), 2018-08-26 to 2021-12-31, Binance's minutes.
Each hour, for each coin, ONE order for the difference between the position wanted and the position held. It lives 60 minutes from the next minute; what is not filled is counted again in the
next hour's difference, at the new price. THREE VARIANTS, no other (172 + 3 = 175):
- near     waits at the best price on our side (the last minute's low for a purchase, its high for a sale: sim.near); not filled, nothing: it goes on waiting, hour after hour
- near2    the same; a coin whose order was not filled two hours in a row in the same way is bought or sold at market the third hour
- half     waits half a usual hourly move (30 days) away; not filled, nothing
FILLS (direction 5's rules, limits/sim.py): beyond the price by one tick, or by 20 bps more (Kraken fills fewer than Binance shows); already beyond when it goes live: a market order at that
open; no candle: no fill. All of the order or nothing. COSTS: 2 bps a filled limit, 9.5 at market; funding as fast.py. A coin whose candles end is closed at its last price, at market.
THE BAR: on BOTH fills t 3.6 after costs, above 0 with the position known one hour later, Sharpe above 0 in 3 of the 4 years 2018-2021.
SHOWN BESIDE: the share filled; what the filled and the missed orders' coins did in the 24 hours after the decision, in the order's way, before costs; the same book at market.
EXPECTED: near passes on neither fill at 20 bps: the missed orders are those that leave in our way (direction 5's finding 3: missed 54 to 135 bps, filled 4 to 26). near2 pays market where it
hurts most. half trades little and holds an old position. If a variant holds, it goes to the checker; if none does, rel24 is closed at this cost.
READ WITH CARE: the 20 bps fill is severe by construction: on prices nobody can predict it costs about 20 bps a fill (test), since it only counts orders the price has left 20 bps behind.
KNOWN AND NOT COUNTED: orders are small (a day's trades spread over 24 hours), under what the exchange accepts for a small account; it would only make the result worse.
ADDED AFTER THE RESULTS (for information, it passes no bar and is no variant): `rel24_fills.py kraken`, the same three with each order needing the price to go beyond it by an amount drawn from what Kraken
filled in 2022 (sim.KRAKEN), 1 draw an order: between the two fills.
Why this can't leak: the position wanted uses closed hours; the price of an order is the last closed minute's; fills are read forward (test: later minutes cut, nothing before changes)."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "limits"), str(HERE.parent / "scales"), str(HERE.parent / "scales/share")]
import numpy as np, pandas as pd, sim; from numba import njit
from beliefs import fast
V = {"near": (0.0, 10 ** 9), "near2": (0.0, 2), "half": (0.5, 10 ** 9)}; FILLS = {"a tick": 0.0, "20 bps": 20e-4}; A0 = "2018-08-26"
@njit(cache=True)
def walk(o, h, l, c, tick, nxt, last, W, S, F, away, after, through, paper):
    """hours k (60 minutes each; W[k]: position wanted, known at the close of hour k) -> for each hour: gain, fee, funding, traded, order's size, filled, order's way, held"""
    n = len(W); R = np.zeros((8, n)); held = 0.0; age = 0; was = 0.0
    for k in range(1, n):
        T = k * 60; c0, c1 = c[T - 1], c[T + 59]
        if T > last:                                            # the coin's candles are over
            if held != 0: R[1, k] = abs(held) * 9.5e-4; R[3, k] = abs(held); held = 0.0
            continue
        R[0, k] = held * (c1 / c0 - 1); D = W[k - 1] - held; s = np.sign(D)
        if abs(D) > 1e-9:
            if s != was: age = 0
            was = s; R[4, k] = abs(D); R[6, k] = s; a = nxt[T]; p = -1.0; fee = 0.0
            if paper: p, fee = c0, 9.5e-4
            elif a < T + 60:
                L = (min(l[T - 1], c0) if s > 0 else max(h[T - 1], c0)) * (1 - s * away * S[k - 1] if away > 0 else 1.0)
                if age >= after or s * (L - o[a]) >= max(tick[a], 1e-12): p, fee = o[a], 9.5e-4
                elif L == L:
                    for j in range(a, T + 60):
                        if (L - l[j] if s > 0 else h[j] - L) >= (max(tick[j], L * 1e-9) + L * through[k]) * (1 - 1e-6): p, fee = L, 2e-4; break
            if p > 0: R[0, k] += D * (c1 / p - 1); R[1, k] = abs(D) * fee; R[3, k] = abs(D); R[5, k] = 1; held += D; age = 0
            else: age += 1
        else: age = 0
        R[2, k] = held * (F[k] if F[k] == F[k] else (0.0000098750 if held > 0 else 0.0)); R[7, k] = held      # no rate on file: a long pays .000237 a day, a short receives nothing
    return R
def coin(a, W, F, away, after, through=0.0, late=0, paper=False):
    """a: the coin's minutes (sim.load); W: hour -> position wanted, stamped by the hour's start; F: funding an hour"""
    n = len(a["c"]) // 60; through = np.interp(np.random.default_rng([ord(x) for x in a["coin"]]).random(n), sim.KRAKEN[1], sim.KRAKEN[0]) * 1e-4 if through == "kraken" else np.full(n, float(through)); ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(n), unit="h"); w = W.reindex(ix).fillna(0).shift(late).fillna(0).to_numpy(); real = np.flatnonzero(a["nxt"] == np.arange(len(a["nxt"])))
    C = a["c"][59:n * 60:60]; S = pd.Series(np.log(C)).diff().rolling(720, min_periods=600).std().to_numpy(); R = walk(a["o"], a["h"], a["l"], a["c"], a["tick"], a["nxt"], int(real[-1]), w, S, F.reindex(ix).to_numpy(), away, after, through, paper)
    d = pd.DataFrame(R.T, ix, ["gain", "fee", "fund", "traded", "order", "filled", "way", "held"]); fwd = pd.Series(C).shift(-24).to_numpy() / C - 1; d["after 24h"] = np.r_[np.nan, fwd[:-1]] * d.way; d["move"] = np.r_[np.nan, C[1:] / C[:-1] - 1]; return d
TARGET = None
def job(j):
    c, away, after, through, late, paper = j; W, F = TARGET; d = coin(sim.load(c, "members"), W[c], F[c], away, after, through, late, paper)[A0:]; o = d[d.order > 0]; q = o.dropna(subset=["after 24h"]); z = lambda m: (float((q["after 24h"] * q.order)[m].sum()), float(q.order[m].sum()))
    return c, d.gain - d.fee - d.fund, d.gain, {"orders": len(o), "filled": int(o.filled.sum()), "traded": float(d.traded.sum()), "fee": float(d.fee.sum()), "gain": float(d.gain.sum()), "did": z(q.filled > 0), "missed": z(q.filled == 0)}
def book(M, away, after, through, late=0, paper=False):
    J = [(c, away, after, through, late, paper) for c in TARGET[0]]; n = M.sum(axis=1).replace(0, np.nan)[A0:]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(job, J, chunksize=4))
    f = lambda k: pd.DataFrame({r[0]: r[k] for r in R}).sum(axis=1).div(n).fillna(0).resample("D").sum(); s = lambda k: sum(r[3][k] for r in R); ratio = lambda k: round(1e4 * sum(r[3][k][0] for r in R) / max(sum(r[3][k][1] for r in R), 1e-9), 1); d, g = f(1), f(2)
    return d, {"t": tt(d), "sharpe": fast.sh(d), "sharpe before costs": fast.sh(g), "years": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "orders filled, of 100": round(100 * s("filled") / max(s("orders"), 1), 1), "a dollar traded, bps: gain, fee": [round(1e4 * s("gain") / s("traded"), 1), round(1e4 * s("fee") / s("traded"), 1)], "traded, share of the market book's": s("traded"), "24 h after, bps: filled, missed": [ratio("did"), ratio("missed")]}
tt = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() > 0 else None
def wanted():
    """rel24 on the 25 most traded at the time, and the funding an hour"""
    import at_the_time as A, shapes3; px = A.merged("1h"); M = A.members(px, "1h"); f = Path.home() / "shapes_E_members.pkl"
    if not f.exists(): shapes3.expected(px, M, True)[0].to_pickle(f)
    C = px["close"]; E = pd.read_pickle(f).astype(float); r = np.log(C).diff(); z = (E / r.rolling(100, min_periods=80).std()).where(M); z = z.where(z.count(axis=1) >= 5); z = z.sub(z.mean(axis=1), axis=0).div(z.std(axis=1), axis=0)
    q = (z.clip(-2, 2) / 2).where(z.abs() > 1, 0).fillna(0).rolling(24, min_periods=1).mean().where(M); W = q.sub(q.mean(axis=1), axis=0).where(q.count(axis=1) >= 5, 0).fillna(0); W = W.loc[:, (W != 0).any()]
    F = fast.cs.funding(pd.date_range(C.index[0].normalize(), C.index[-1].normalize()), list(W.columns)); F.index.name = None; return px, M, W, F.reindex(C.index.normalize()).set_axis(C.index) / 24
def made_up(seed, n=60 * 24 * 60):
    g = np.random.default_rng(seed); c = 100 * np.exp(np.cumsum(g.standard_normal(n) * 6e-4)); c = np.round(c, 3); o = np.r_[c[0], c[:-1]]; a = {"o": o, "c": c, "h": np.maximum(o, c), "l": np.minimum(o, c), "tick": np.full(n, .001), "nxt": np.arange(n), "t0": 25245360 // 1440 * 1440}; return a
if __name__ == "__main__":
    if sys.argv[1] == "test":
        G = {(n, f): [] for n in V for f in FILLS}
        for s in range(30):
            a = made_up(s); ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(1440), unit="h"); g = np.random.default_rng(1000 + s); W = pd.Series(g.standard_normal(1440), ix).rolling(24, min_periods=1).mean(); F = pd.Series(0.0, ix)
            for n, (w, k) in V.items():
                for f, t in FILLS.items(): d = coin(a, W, F, w, k, t); G[n, f].append((d.gain.sum(), d.traded.sum()))
            if s == 0:
                cut = {k: (v[:60 * 900] if isinstance(v, np.ndarray) else v) for k, v in a.items()}; cols = ["gain", "fee", "traded", "held"]
                for n, (w, k) in V.items(): assert np.allclose(coin(a, W, F, w, k)[cols][:899], coin(cut, W, F, w, k)[cols][:899]), "later minutes change an earlier hour"
                C = pd.DataFrame({"BTC": a["c"][59::60]}, ix); d = coin(a, W, F, 0, 0, paper=True); x = fast.run(W.to_frame("BTC"), {"close": C, "bar": "1h", "from": None}); assert np.allclose(d.gain, x[2].BTC, atol=1e-9) and np.allclose(d.fee, x[3].BTC, atol=1e-9), "bought at once at the close: not fast.py's answer"
        for k, v in G.items(): v = np.array(v); m = 1e4 * v[:, 0] / v[:, 1]; print(*k, "| on prices nobody can predict, gain a dollar traded before costs, bps:", round(m.mean(), 2), "error", round(m.std() / len(m) ** .5, 2))
        b = {k: np.full(180, 100.0) for k in "ohlc"}; b |= {"tick": np.full(180, .01), "nxt": np.arange(180), "t0": 0}; W = pd.Series([0., 1., 1.], pd.to_datetime([0, 3600, 7200], unit="s")); F = W * 0; x = lambda low, t=0.0: (b["l"].__setitem__(150, low), coin(b, W, F, 0., 9, t).filled.iloc[2])[1]
        assert [x(100.0), x(99.99), x(99.85, 20e-4), x(99.78, 20e-4)] == [0, 1, 0, 1], "fills: a touch, a tick, 15 bps, 22 bps beyond"; print("later minutes cut: nothing before changes; at the close: fast.py's own answer; a touch is not a fill")
    if sys.argv[1] == "run":
        px, M, W, F = wanted(); have = {f.stem for f in (sim.CACHE / "members").glob("*.npz")}; miss = set(W) - have; print(W.shape[1], "coins; without minutes:", sorted(miss), "| their share of the money wanted", round(float(W[list(miss)].abs().sum().sum() / W.abs().sum().sum()), 4), flush=True); W = W[[c for c in W if c in have]]; TARGET = (W, F); O = {}
        d, O["at market, at the close (not a variant)"] = book(M, 0, 0, 0, paper=True); base = O["at market, at the close (not a variant)"]["traded, share of the market book's"]; O["at market, at the close (not a variant)"]["late, t"] = tt(book(M, 0, 0, 0, 1, True)[0])
        for n, (w, k) in V.items():
            for f, t in FILLS.items():
                d, o = book(M, w, k, t); o["late, t"] = tt(book(M, w, k, t, 1)[0]); m = px["close"].pct_change(fill_method=None).where(M).mean(axis=1).resample("D").sum().reindex(d.index); e = d - d.cov(m) / m.var() * m; o["without the market, t"] = tt(e)
                o["passes"] = bool(o["t"] >= 3.6 and o["late, t"] > 0 and sum(o["years"].get(y, 0) > 0 for y in range(2018, 2022)) >= 3); O[f"{n}, {f}"] = o; d.rename("x").to_csv(HERE / f"tables/rel24 {n} {f}.csv.gz", float_format="%.6g")
        for k, o in O.items(): o["traded, share of the market book's"] = round(o["traded, share of the market book's"] / base, 2); print(k, json.dumps(o))
        (HERE / "tables/rel24_fills.json").write_text(json.dumps(O, indent=0) + "\n")
    if sys.argv[1] == "kraken":
        px, M, W, F = wanted(); TARGET = (W, F); O = {n: (lambda r: {**r[1], "late, t": tt(book(M, w, k, "kraken", 1)[0])})(book(M, w, k, "kraken")) for n, (w, k) in V.items()}; [print(n, json.dumps(o)) for n, o in O.items()]; (HERE / "tables/rel24_fills_kraken.json").write_text(json.dumps(O, indent=0) + "\n")
