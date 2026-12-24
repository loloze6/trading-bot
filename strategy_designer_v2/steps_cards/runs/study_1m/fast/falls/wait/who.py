"""Who starts buying around the 12th hour after a fall shared by nearly all coins? (asked by the study session after wait.py and when.py; due 18:00 Paris)
  STUDY_CACHE=DIR VENV_PYTHON falls/wait/who.py fetch     free public files (data.binance.vision, no key), outside git: STUDY_CACHE/hours
  ... who.py                                              -> who.json, who_by_hour.csv
WRITTEN BEFORE ANY FIGURE (2026-12-24, 12:20 Paris; seen already: the price's path, wait.py and when.py).
- Moments, coins, vote as wait.py (T the sign; the average of the coins; a moment one vote). FIRST half = hours 1 to 12 after T, SECOND = 13 to 24. 2022-26, and 2018-21 beside (perpetual from 2020, open contracts from 2020-09: fewer moments, counted).
- EIGHT MEASURES, each against the coin's own average over the 30 days before T: 1 spot buyers' share (dollars bought by those who come to trade / dollars traded), 2 the perpetual's; both BEYOND what the hour's own price move usually brings (a line fitted by coin and era on all hours:
  a rise and buying are the same thing seen twice); 3 spot dollars traded, 4 perpetual dollars (logarithm); 5 open contracts, in coins (change inside the half); 6 funding (for 8 hours, last one paid); 7 the perpetual's price over spot; 8 spot's share of all dollars.
- 28 CELLS, no other:
  A (8) each measure, second half minus first: what changes when the price starts back.
  B (10) each measure in the first half, and the first half's return, and the fall of the 24 h before T: its link (ranks) with the return of the second half: do falls that come back look different BEFORE they do?
  C (2) spot, perpetual: buyers' share beyond the price, one hour, and the average coin's NEXT hour, inside hours 1 to 24: who comes first.
  D (8) the clock: the average hourly return in hours 1 to 24 by UTC block 0-5, 6-11, 12-17, 18-23 (4); hours before and after the first UTC midnight (2); second half when T falls on Saturday or Sunday minus the other days (1); bitcoin minus the average coin in the second half (1).
- ERROR between moments. LUCK: all cells but the two of open contracts recomputed on the moments moved by whole days, 500 times: the largest of the cells in errors, 95 of 100 under = the bar. A FACT = beyond that bar in 2022-26, and the same sign beyond 1 error in 2018-21. Else "not told".
- Shown without test: every measure hour by hour, and for the third of moments that came back most and least in the second half.
- EXPECTED: dollars traded fall from the first half to the second (a fall's noise dies out): the only sure cell. Open contracts go down in the first half (positions closed by force) and stop in the second. Spot buys first, weakly. No clock. In B nothing beyond luck: if a sign told the good falls from the bad, four splits by the design session would have hinted at it.
Why this can't leak: a description of what surrounds past moments; B and C use only hours before the return they are set against, except the fitted line (whole era), which no rule could use as it is."""
import io, json, os, sys, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, pandas as pd
import wait, sim, fetch_minutes as fm
D = sim.CACHE.parent / "hours"; COINS = wait.COINS; URL = "https://data.binance.vision/data"; perp = lambda c: ("1000" if c == "PEPE" else "") + c + "USDT"; hour = lambda t: (np.where(t > 1e14, t // 1000, t) // 3600000).astype("int64")
def table(b): z = zipfile.ZipFile(io.BytesIO(b)); return pd.read_csv(z.open(z.namelist()[0]), header=None, dtype=str)
def fetch(j):
    c, kind = j; f = D / f"{kind}_{c}.npz"
    if f.exists(): return c, kind, "have"
    if kind == "open":
        T = (wait.moments()["T"]); days = sorted({(t + pd.Timedelta(days=k)).strftime("%Y-%m-%d") for t in T[T >= "2020-09-01"] for k in (0, 1)} | {t.strftime("%Y-%m-%d") for t in T[T >= "2020-09-01"] + pd.Timedelta(hours=25)}); us = [f"{URL}/futures/um/daily/metrics/{perp(c)}/{perp(c)}-metrics-{d}.zip" for d in days if d < "2026-09-01"]
    else:
        ms = pd.period_range("2017-11" if kind == "spot" else "2020-01", "2026-08", freq="M"); p = c + "USDT" if kind == "spot" else perp(c); us = [f"{URL}/{'spot' if kind == 'spot' else 'futures/um'}/monthly/{f'fundingRate/{p}/{p}-fundingRate' if kind == 'funding' else f'klines/{p}/1h/{p}-1h'}-{m}.zip" for m in ms]
    with ThreadPoolExecutor(12) as ex: got = [table(b) for b in ex.map(fm.get, us) if b]
    if not got: return c, kind, 0
    d = pd.concat(got)
    if kind == "open": d = d[d[0].str.startswith("20")]; t = pd.to_datetime(d[0]); on = ((t.dt.minute == 0) & (t.dt.second < 60)).to_numpy(); h = (t[on].astype("datetime64[s]").astype("int64") // 3600).to_numpy(); V = {"x": d[2][on].astype(float).to_numpy()}
    else:
        d = d[d[0].str.isdigit()]; h = hour(d[0].astype("int64").to_numpy())
        V = {"x": d[2].astype(float).to_numpy() * 8 / d[1].astype(float).to_numpy()} if kind == "funding" else {"c": d[4].astype(float).to_numpy(), "usd": d[7].astype(float).to_numpy(), "buy": d[10].astype(float).to_numpy()}; h = h + (kind != "funding")       # an hour is named by its close
    i = np.unique(h, return_index=True)[1]; assert h.max() <= pd.Timestamp("2026-09-01").timestamp() // 3600; f.parent.mkdir(exist_ok=True); np.savez(f, h=h[i], **{k: v[i] for k, v in V.items()}); return c, kind, len(i)
NAMES = ["spot buyers' share", "perpetual buyers' share", "spot dollars", "perpetual dollars", "open contracts", "funding", "perpetual over spot", "spot's share of dollars"]; H0 = int(pd.Timestamp("2017-11-01").timestamp() // 3600); H1 = int(pd.Timestamp("2026-09-01").timestamp() // 3600); S = np.arange(H0, H1 + 1); ERA = (int(pd.Timestamp("2022-01-01").timestamp() // 3600))
def panel():
    """-> returns (hours x coins), 8 measures (hours x coins), each less its 30 days before (open contracts: the logarithm, no average)"""
    def get(kind, c, k):
        f = D / f"{kind}_{c}.npz"
        if not f.exists(): return np.full(len(S), np.nan)
        z = np.load(f); return pd.Series(z[k], z["h"]).reindex(S).to_numpy()
    P = np.full((9, len(S), len(COINS)), np.nan); new = S > ERA
    for n, c in enumerate(COINS):
        s, p = ({k: get(kind, c, k) for k in ("c", "usd", "buy")} for kind in ("spot", "perp")); r = np.diff(np.log(s["c"]), prepend=np.nan); age = np.cumsum(np.isfinite(s["c"])) > 720; P[0, :, n] = np.where(age, r, np.nan)
        for q, x in ((0, s), (1, p)):
            y = np.where(x["usd"] > 0, x["buy"] / np.where(x["usd"] > 0, x["usd"], 1), np.nan); own = np.diff(np.log(x["c"]), prepend=np.nan)
            for e in (new, ~new):
                ok = e & np.isfinite(y) & np.isfinite(own); w = np.clip(own, -.03, .03)
                if ok.sum() > 1000: b = np.polyfit(w[ok], y[ok], 1); y[e] = y[e] - np.polyval(b, w[e])
            P[1 + q, :, n] = y
            with np.errstate(divide="ignore"): P[3 + q, :, n] = np.where(x["usd"] > 0, np.log(x["usd"]), np.nan)
        P[5, :, n] = np.log(get("open", c, "x")); P[6, :, n] = pd.Series(get("funding", c, "x")).ffill(limit=8).to_numpy(); P[7, :, n] = p["c"] / (s["c"] * (1000 if c == "PEPE" else 1)) - 1; P[8, :, n] = s["usd"] / (s["usd"] + p["usd"])
    B = P.copy()
    for m in (1, 2, 3, 4, 6, 7, 8): B[m] = P[m] - pd.DataFrame(P[m]).rolling(720, min_periods=500).mean().to_numpy()       # an hour's own 30 days; at T it is the 30 days before T
    base = np.stack([P[m] - B[m] for m in range(9)]); return P, base
def around(P, base, t):
    """-> moments x 9 x 25 (hours 0 to 24 after T), the average of the coins; measures less the 30 days before T; nan where fewer than 3 coins"""
    i = t - H0; X = P[:, i[:, None] + np.arange(25)[None]]; X = X.copy()                       # 9, moments, hours, coins
    for m in (1, 2, 3, 4, 6, 7, 8): X[m] -= base[m][i][:, None, :]
    X[5] -= X[5][:, :1]; n = np.isfinite(X).sum(3); return np.where(n >= 3, np.nanmean(np.where(n[..., None] >= 3, X, 0), 3), np.nan).transpose(1, 0, 2)
def tv(x): x = x[np.isfinite(x)]; return (x.mean(), x.std(ddof=1) / len(x) ** .5, len(x)) if len(x) > 7 else (np.nan, np.nan, len(x))
def link(a, b):
    ok = np.isfinite(a) & np.isfinite(b); n = ok.sum()
    if n < 8: return np.nan, np.nan, n
    r = np.corrcoef(pd.Series(a[ok]).rank(), pd.Series(b[ok]).rank())[0, 1]; return r, ((1 - r * r) / (n - 2)) ** .5, n
def cells(A, R, t, P):
    """A: around(); R: bitcoin's hours; -> {cell: (value, error, moments)}"""
    r = A[:, 0]; f, s = r[:, 1:13].sum(1), r[:, 13:25].sum(1); o = {}; F = np.nanmean(A[:, :, 1:13], 2); G = np.nanmean(A[:, :, 13:25], 2); F[:, 5], G[:, 5] = A[:, 5, 12], A[:, 5, 24] - A[:, 5, 12]
    for m, n in enumerate(NAMES, 1): o["A " + n] = tv(G[:, m] - F[:, m])
    for m, n in enumerate(NAMES, 1): o["B " + n] = link(F[:, m], s)
    o["B return of the first half"] = link(f, s); before = np.nanmean(np.nansum(P[0][(t - H0)[:, None] - np.arange(24)[None]], 1), 1); o["B the fall before T"] = link(before, s)
    for m, n in ((1, "spot"), (2, "perpetual")): x, y = A[:, m, 1:24], r[:, 2:25]; x = x - np.nanmean(x, 1, keepdims=True); y = y - np.nanmean(y, 1, keepdims=True); o[f"C {n} buyers, then the next hour"] = tv(np.nansum(x * y, 1) / np.nanmean(np.nansum(x * x, 1)) * np.nanstd(x) * np.where(np.isfinite(x).all(1), 1, np.nan))
    h = (t[:, None] + np.arange(1, 25) - 1) % 24; q = r[:, 1:25]
    for b in range(4): o[f"D UTC {6 * b}-{6 * b + 5}, an hour"] = tv(np.nanmean(np.where(h // 6 == b, q, np.nan), 1))
    left = (-t) % 24; k = np.arange(1, 25)[None] <= left[:, None]; o["D before the first midnight, an hour"] = tv(np.nanmean(np.where(k, q, np.nan), 1)); o["D after it, an hour"] = tv(np.nanmean(np.where(~k, q, np.nan), 1))
    we = ((t // 24 + 3) % 7) >= 5; a, b = tv(s[we]), tv(s[~we]); o["D second half, weekend minus week"] = (a[0] - b[0], (a[1] ** 2 + b[1] ** 2) ** .5, a[2]); o["D bitcoin minus the average coin, second half"] = tv(R[:, 13:25].sum(1) - s); return o
if __name__ == "__main__":
    if sys.argv[1:] == ["fetch"]:
        with ProcessPoolExecutor(4) as ex:
            for r in ex.map(fetch, [(c, k) for k in ("spot", "perp", "funding", "open") for c in COINS]): print(*r, flush=True)
        sys.exit()
    import warnings; warnings.filterwarnings("ignore")
    M = wait.moments(); t = (M["T"].astype("datetime64[s]").astype("int64") // 3600).to_numpy(); P, base = panel(); btc = COINS.index("BTC"); bt = lambda t: P[0][(t - H0)[:, None] + np.arange(25)[None], btc]; out, H = {}, []; rng = np.random.default_rng(12)
    for era, z, lo, hi in (("2022-26", t >= ERA, ERA, H1 - 30), ("2018-21", t < ERA, H0 + 2200, ERA - 30)):
        u = t[z]; A = around(P, base, u); o = cells(A, bt(u), u, P); days = (hi - lo) // 24; L = []
        for k in rng.integers(4, days - 4, 500): v = lo + (u - lo + 24 * k) % (24 * days); q = cells(around(P, base, v), bt(v), v, P); L.append(max(abs(a / e) for n, (a, e, _) in q.items() if "open contracts" not in n and e > 0))
        out[era] = {"moments": int(z.sum()), "luck: the largest of the cells, in errors, middle and 95 of 100 under": [round(float(np.quantile(L, v)), 2) for v in (.5, .95)], "cells": {n: {"value": float(a), "error": float(e), "errors": round(float(a / e), 2), "moments": int(m)} for n, (a, e, m) in o.items()}}
        s = A[:, 0, 13:25].sum(1); g = pd.qcut(s, 3, labels=["came back least", "middle", "came back most"])
        for nm, w in (("all", np.ones(len(s), bool)), ("came back most", g == "came back most"), ("came back least", g == "came back least")):
            X = np.nanmean(A[w], 0); X[0] = np.cumsum(np.nan_to_num(X[0] * (np.arange(25) > 0))); H.append(pd.DataFrame(X.T, columns=["price since T"] + NAMES).assign(era=era, group=nm, hour=range(25), moments=int(w.sum())))
    a, b = out["2022-26"], out["2018-21"]; bar = a["luck: the largest of the cells, in errors, middle and 95 of 100 under"][1]
    for n, q in a["cells"].items(): p = b["cells"][n]; q["told"] = bool(abs(q["errors"]) > bar and p["errors"] * np.sign(q["errors"]) > 1)
    pd.concat(H).to_csv(wait.HERE / "who_by_hour.csv", index=False, float_format="%.6g"); (wait.HERE / "who.json").write_text(json.dumps(out, indent=1) + "\n")
    for e in out: print(e, {k: v for k, v in out[e].items() if k != "cells"})
    print(pd.DataFrame({n: {"2022-26": q["value"], "error": q["error"], "errors": q["errors"], "n": q["moments"], "told": q["told"], "2018-21": b["cells"][n]["value"], "errors ": b["cells"][n]["errors"], "n ": b["cells"][n]["moments"]} for n, q in a["cells"].items()}).T.to_string())
