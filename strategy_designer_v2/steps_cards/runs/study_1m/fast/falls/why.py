"""Dig 7, falls, question 1: why do some shared falls come back and others go on?   VENV_PYTHON falls/why.py losers|splits|early|wait   -> falls/tables/why_*.csv
Written before looking (the averages of moments.py's print are known; no split of mine was read).
LOSERS: the 20 worst of the design list after 24 h, one line each with all that was known, beside the middle of all the others. Read by eye: a description.
SPLITS: every known column, plus the S&P 500's last closed day and last 5 closed days (FRED; a New York day counts from 21:00 UTC), New York open or not, and the perpetual's price over spot (Binance premium index, mean of the coins, that hour and its change over 24 h; from 2020). Rank link with the average coin's next 24 h. Main list: design, 2018-21 and 2022-26; second reading: cells' list, all years.
 LUCK: outcomes dealt again among the moments of a period, 2,000 times: how many of the links reach 2 errors, and how many have one sign in both periods and 2 errors over all years.
 NAMED only if: same sign in both periods, 2.5 errors over all years, same sign in cells' list. About 28 things: 0.3 expected by luck.
EARLY: what is known LATER: the move in the first 1, 4, 12 hours after the buy against what remains to 24 h; and falls still lower than the start after 4 or 12 h against those above: can the losers be left, or the buy delayed until it turns?
WAIT: why the design session's +0.12 % after 4 h, +1.19 after 24, and my minutes' curve (bought 1 min to 4 h after: the same gain; 24 h after: nothing) and my coin-by-coin 90 against 30. Gain of the hours 0-4, 4-8, 8-12, 12-16, 16-20, 20-24, 24-36, 36-48 after the buy, by list and period; and the design moments whose sign is depth over one usual day against not.
EXPECTED: losers = falls inside a longer fall with a cause of their own (a failure, a war), told by nothing known but perhaps many falls before and stocks falling; early: a fall that is lower after 4 h stays so, no gain in knowing it.
Why this can't leak: known columns end at the hour; EARLY uses hours after the buy and only for what comes after them."""
import sys, io, json, zipfile, time, urllib.request, urllib.error, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import moments as M
HERE = M.HERE; T = HERE / "tables"; PF = Path.home() / "perp_1m/premium.pkl"; H1 = pd.Timedelta("1h")
def save(R, n): O = pd.DataFrame(R); O.to_csv(T / f"{n}.csv", index=False); print(O.to_string(index=False)); return O
def month(a):
    c, m = a; s = {"PEPE": "1000PEPE"}.get(c, c)
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/premiumIndexKlines/{s}USDT/1h/{s}USDT-1h-{m}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return c, None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4], low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); return c, pd.Series(1e4 * d[4].to_numpy(), pd.to_datetime(d[0].astype("int64"), unit="ms") + H1)
def premium():
    if PF.exists(): return pd.read_pickle(PF)
    cs = [c for c in M.prices().columns]
    with ThreadPoolExecutor(24) as ex: g = list(ex.map(month, [(c, str(m)) for c in cs for m in pd.period_range("2020-01", "2026-08", freq="M")]))
    o = pd.DataFrame({c: pd.concat([x for k, x in g if k == c and x is not None]).groupby(level=0).last() for c in cs if any(k == c and x is not None for k, x in g)}); s = o.where(o.abs() < 300).mean(axis=1); s.to_pickle(PF); return s
def data():
    K = pd.read_csv(HERE / "moments.csv", parse_dates=["known at"]); A = pd.read_csv(HERE / "moments_after.csv", parse_dates=["known at"]); D = K.merge(A, on=["list", "known at"]); sp = pd.read_csv(M.ROOT / "trading-bot/local_data/fred_SP500_1d.csv"); v = pd.Series(pd.to_numeric(sp[[c for c in sp.columns if c.lower() in ("close", "value", "sp500")][0]], errors="coerce").to_numpy(), pd.to_datetime(sp.iloc[:, 0]).dt.tz_localize(None).dt.normalize() + pd.Timedelta("21h")).dropna(); d1, d5 = 100 * v.pct_change(), 100 * v.pct_change(5); at = lambda s, t: float(s[:t].iloc[-1]) if len(s[:t]) and np.isfinite(s[:t].iloc[-1]) else np.nan; D["S&P last closed day %"], D["S&P last 5 days %"] = [at(d1, t) for t in D["known at"]], [at(d5, t) for t in D["known at"]]; ny = D["known at"].dt.tz_localize("UTC").dt.tz_convert("America/New_York"); D["New York open"] = ((ny.dt.dayofweek < 5) & (ny.dt.hour >= 10) & (ny.dt.hour < 16)).astype(int); p = premium(); D["perpetual over spot, bps"] = p.reindex(D["known at"]).to_numpy(); D["its change over 24 h"] = (p - p.shift(24)).reindex(D["known at"]).to_numpy(); D["weekend"] = (D.weekday >= 5).astype(int); return D
NOT = ("list", "known at", "other", "weekday")
def cols(D): return [c for c in D.columns if c not in NOT and not c.startswith(("after ", "lowest "))]
def losers():
    D = data(); d = D[D.list == "design"].copy(); w = d.nsmallest(20, "after 24 h %"); sh = ["known at", "after 24 h %", "after 4 h %", "after 72 h %", "lowest within 72 h %", "fall 24 h %", "part 4 h", "from 7-day high %", "market 30 d %", "falls in the 10 days before", "bitcoin less coins 24 h %", "S&P last closed day %", "S&P last 5 days %", "perpetual over spot, bps", "contracts", "weekday", "hour"]; O = w[sh].round(1); O.to_csv(T / "why_losers.csv", index=False); print(O.to_string(index=False)); c = cols(D); rest = d.drop(w.index); print("\nmiddle of the 20 | of the others"); print(pd.DataFrame({"the 20": w[c].median(), "the others": rest[c].median()}).round(2).T.to_string()); print("the 20 lose", round(w["after 24 h %"].sum()), "points; all 195 together make", round(d["after 24 h %"].sum()))
def splits():
    D = data(); y = "after 24 h %"; rng = np.random.default_rng(0); G = {"2018-21": D[(D.list == "design") & (D["known at"] < "2022")], "2022-26": D[(D.list == "design") & (D["known at"] >= "2022")], "all": D[D.list == "design"], "cells": D[D.list == "cells"]}; C = cols(D)
    def lk(z, c, yy=None): v = pd.DataFrame({"x": z[c], "y": z[y] if yy is None else yy}).dropna(); n = len(v); return (float(v.x.rank().corr(v.y.rank())), n) if n > 15 and v.x.nunique() > 1 else (np.nan, n)
    R = []
    for c in C:
        r = {"known": c}
        for g, z in G.items(): u, n = lk(z, c); r[f"{g}: link"], r[f"{g}: errors"] = round(u, 2), round(u * n ** .5, 1)
        z = G["all"][[c, y]].dropna(); hi = z[c] > z[c].median(); r["high half %"], r["low half %"], r["moments"] = round(z[y][hi].mean(), 2), round(z[y][~hi].mean(), 2), len(z); R.append(r)
    O = pd.DataFrame(R); s = np.sign(O[["2018-21: link", "2022-26: link", "cells: link"]]); O["NAMED"] = (s.nunique(axis=1) == 1) & O["2018-21: link"].notna() & (O["all: errors"].abs() >= 2.5); O = O.sort_values("all: errors", key=abs, ascending=False); O.to_csv(T / "why_splits.csv", index=False); print(O.to_string(index=False)); two, both = [], []
    for _ in range(500):
        e = {g: pd.Series(rng.permutation(z[y].to_numpy()), z.index) for g, z in G.items() if g in ("2018-21", "2022-26")}; ea = pd.concat(e.values()); L = {c: (lk(G["2018-21"], c, e["2018-21"])[0], lk(G["2022-26"], c, e["2022-26"])[0], (lambda t: t[0] * t[1] ** .5)(lk(G["all"], c, ea))) for c in C}; two.append(sum(abs(v[2]) >= 2 for v in L.values())); both.append(sum(abs(v[2]) >= 2.5 and v[0] * v[1] > 0 for v in L.values()))
    print("things", len(C), "| at 2 errors over all years: seen", int((O["all: errors"].abs() >= 2).sum()), "luck mean, 95th", round(np.mean(two), 1), int(np.quantile(two, .95)), "| one sign in both and 2.5:", int(((O["all: errors"].abs() >= 2.5) & (O["2018-21: link"] * O["2022-26: link"] > 0)).sum()), "luck mean", round(np.mean(both), 2))
def path():
    P = M.prices(); P.index = P.index + H1; K = pd.read_csv(HERE / "moments.csv", parse_dates=["known at"]); o = {}
    for l, t in zip(K.list, K["known at"]): i = P.index.get_indexer([t + H1])[0]; o[l, t] = 100 * ((P.iloc[i:i + 73] / P.iloc[i]).mean(axis=1).to_numpy() - 1) if i >= 0 and i + 73 <= len(P) else np.full(73, np.nan)
    Y = pd.DataFrame(o).T; return Y
f = lambda v: f"{v.mean():+.2f} ({v.mean() / (v.std() / len(v) ** .5):+.1f}), {100 * (v > 0).mean():.0f}" if len(v) > 4 else ""
def early():
    Y = path(); R = []
    for l in ("design", "cells"):
        for e, a, b in (("2018-21", "2018", "2022"), ("2022-26", "2022", "2027")):
            z = Y.loc[l]; z = z[(z.index >= a) & (z.index < b)].dropna()
            for h in (1, 4, 12):
                rest = 100 * ((1 + z[24] / 100) / (1 + z[h] / 100) - 1); up = z[h] > 0; R.append({"list": l, "years": e, "looked at after": f"{h} h", "above its price": int(up.sum()), "then to 24 h: above, % (errors), up of 100": f(rest[up]), "below": int((~up).sum()), "then to 24 h: below": f(rest[~up]), "below by over 3 %": int((z[h] < -3).sum()), "then ": f(rest[z[h] < -3]), "link of first part and rest": round(float(z[h].corr(rest, method="spearman")), 2)})
    save(R, "why_early")
def wait():
    Y = path(); R = []; K = pd.read_csv(HERE / "moments.csv", parse_dates=["known at"]).set_index(["list", "known at"]); B = [(0, 4), (4, 8), (8, 12), (12, 16), (16, 20), (20, 24), (24, 36), (36, 48)]
    for l in ("design", "cells", "design, one usual day down or more", "design, less"):
        for e, a, b in (("2018-21", "2018", "2022"), ("2022-26", "2022", "2027")):
            n = l.split(",")[0]; z = Y.loc[n]; dp = K.loc[n]["fall in usual days"].reindex(z.index); z = z[(z.index >= a) & (z.index < b) & ((dp <= -1) if "more" in l else (dp > -1) if "less" in l else True)].dropna(); R.append({"list": l, "years": e, "moments": len(z)} | {f"{x}-{y} h": f(100 * ((1 + z[y] / 100) / (1 + z[x] / 100) - 1)).split(",")[0] for x, y in B} | {"0-24": f(z[24])})
    save(R, "why_wait")
if __name__ == "__main__": pd.set_option("display.width", 300); pd.set_option("display.max_columns", 50); globals()[sys.argv[1]]()
