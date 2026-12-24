"""Dig 3, step 4: the two factors of rule 21 on an account that must share its money. Written after why.py, before any figure here (2026-12-24). Observation 2022-01 to 2026-08, each year apart; no rule is proposed.
  VENV_PYTHON -W ignore cells/factors.py   -> tables/factors.json
ACCOUNT: all its money, no borrowing. At each hour every bet open gets 1/5 of the account, or 1/n of it when n > 5 are open (so never more than the whole). Trades counted on what really changes, cost = the coin's own of the year,
funding as fast.py, Binance spot, from the next hour.
WHAT IS WATCHED (4, none chosen after its figure): `state, fall`: a coin in THE STATE (why.py: usual daily move 13 times its cost or more, largest fifth of expected moves) that fell over 24 hours is bought and kept 24 hours after the
last such hour, with no signal | `learning`: all its positions | `learning, in the state`: those opened in the state, both ways | `learning, purchases in the state`.
SHOWN by year: net gain a dollar traded (bps), dollars traded a day / the account, their product (% a day), Sharpe, worst fall, hours with a bet of 100; the same one hour late; without the 10 best days of all; and how many dollars could
go through it: at 1 % of the coin's average hourly traded value on Kraken Futures that year (joined files), the account at which its middle order reaches it.
AND `hours` BEFORE COST by MOVE: does a coin that moves more for its cost give more to a fast rule before cost, or only pay less?
EXPECTED: the state alone 10 to 30 bps a dollar, 0.3 to 0.6 account a day, nothing in 2026; learning's purchases in the state 20 bps, under 1 account a day: about 0.1 % a day, far from 2 %."""
import json
import numpy as np, pandas as pd, map as M
from map import CACHE, T, YEARS
import sys; sys.path.insert(0, str(M.HERE)); import build as b; from build import r, fast, NEW, LAST
px = r.binance("1h"); C = px["close"]; m, z, _ = pd.read_pickle(CACHE / "classes.pkl"); F = C.ffill(limit=3); S = ((m >= 2) & (z == 4)).reindex(C.index).fillna(False); K = b.costs(); cost = pd.DataFrame({c: K.loc[c].reindex(np.clip(C.index.year, 2022, 2026)).to_numpy() for c in C}, C.index); q = pd.read_csv(b.FAST / "learning/tables/final_changes.csv.gz", parse_dates=["known_at"]); q["t"] = q.known_at - pd.Timedelta("1h")
L = q.pivot(index="t", columns="coin", values="way").reindex(C.index).ffill().fillna(0).reindex(columns=C.columns, fill_value=0); new = L.ne(L.shift()) & L.ne(0); inside = S.where(new).astype(float).where(new).ffill().fillna(0) > 0; P = {"state, fall": ((S & (F / F.shift(24) - 1 < 0)).astype(float).rolling(24, min_periods=1).max()), "learning": L, "learning, in the state": L.where(inside, 0), "learning, purchases in the state": L.where(inside & (L > 0), 0)}
val = {}
for c in C:
    d = pd.read_csv(fast.cs.LOCAL / f"joined/kraken_{c}USD_1h.csv", usecols=["timestamp", "close", "volume"]); d.index = pd.to_datetime(d.timestamp); d = d["2022-09":LAST]; v = d.close * d.volume; val[c] = v.groupby(v.index.year).mean()
val = pd.DataFrame(val).T; O = {}
def account(p, late=0):
    p = p.where(C.notna()).ffill().fillna(0); n = p.abs().sum(axis=1); w = p.div(np.maximum(n, 5), axis=0); h = w.shift(1 + late).fillna(0)[NEW:]; R = F.pct_change(fill_method=None).fillna(0)[NEW:]; t = h.diff().abs().fillna(h.abs()); U = fast.cs.funding(pd.date_range(NEW, LAST), list(C.columns)); U.index.name = None; U = U.reindex(h.index.normalize()).set_axis(h.index); f = h * U.fillna((h > 0) * .000237) / 24
    g = h * R; return h, t, g - t * cost[NEW:] - f, g
for n, p in P.items():
    h, t, x, g = account(p); lt = account(p, 1)[2].sum(axis=1); d = x.sum(axis=1).resample("D").sum(); o = {}; ld = lt.resample("D").sum(); od = t.where(t > 1e-9)
    for y in [*YEARS, "all"]:
        k = slice(str(y), str(y)) if y != "all" else slice(NEW, LAST); D = d[k]; e = (1 + D).cumprod(); tr = float(t[k].sum().sum()) / len(D); room = None
        if y != "all": mid = od[k].stack(); cap = val[y].reindex(mid.index.get_level_values(1)).to_numpy() * .01 / mid.to_numpy(); room = round(float(np.nanmedian(cap)), -2)
        o[str(y)] = {"net a dollar traded, bps": round(1e4 * float(D.sum() / t[k].sum().sum()), 1), "before cost": round(1e4 * float(g[k].sum().sum() / t[k].sum().sum()), 1), "traded a day, accounts": round(tr, 2), "a day, %": round(100 * float(D.mean()), 3), "its error": round(100 * float(D.std() / len(D) ** .5), 3), "sharpe": fast.sh(D), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1), "hours with a bet, of 100": round(100 * float((h[k].abs().sum(axis=1) > 0).mean())), "one hour late, a day %": round(100 * float(ld[k].mean()), 3), "account at which the middle order is 1 % of an hour, USD": room}
    o["all"]["without its 10 best days, a day %"] = round(100 * float(d.drop(d.nlargest(10).index).mean()), 3); O[n] = o
w = pd.read_csv(T / "one_way.csv"); w = w[w.by == "MOVE"]; O["before cost by MOVE, 0 to 4, bps a dollar, by year"] = {s: {int(y): g.sort_values("class")["before cost"].round(1).tolist() for y, g in w[w.source == s].groupby("year")} for s in ("hours", "shapes", "learning")}
(T / "factors.json").write_text(json.dumps(O, indent=1) + "\n")
for n, o in O.items():
    print(n); [print("  ", y, json.dumps(v)) for y, v in o.items()]
