"""Finding 11, part 3: the money really traded by one account holding the 60 daily strategies (one order a coin a day, its size kept at the replay's), against the
82 % of the strategies' own trades that finding 11 charges. Then the 5 rebuilt strategies together, filled at the close and one hour later.
  CACHE=DIR VENV_PYTHON check_orders.py   -> orders.json      Why this can't leak: a count of trades on finished records; nothing is chosen."""
import hashlib, json, os, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from my_judge import DATA
import rebuild_traded as T, rebuild_bot as B
if __name__ == "__main__":
    P, x, s, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); parts = []
    for k, w in Wt.items():
        a, z = T.W[k]["test"]["start"], T.W[k]["test"]["end"]
        parts.append(pd.concat([P[h][(P[h].index.get_level_values(0) >= a) & (P[h].index.get_level_values(0) <= z)] * v for h, v in w.items() if T.ROWS[h]["bar"] == "1d"]).groupby(level=[0, 1]).sum())
    d = pd.concat(parts).sort_index(); C = {}
    for c in d.index.get_level_values("coin").unique(): q = pd.read_csv(DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"]); C[c] = pd.Series(q.close.to_numpy(), pd.to_datetime(q.timestamp.str[:10]))[:"2026-08-31"]
    r = pd.DataFrame(C).pct_change(fill_method=None).fillna(0); n = d.ret.unstack("coin").notna().sum(axis=1); days = pd.date_range("2022-01-01", "2026-08-31"); size = T.table(d.ret.groupby(level="day").mean())["size"]; size = s
    held = (d.prev_pos.unstack("coin").mul(size / n, axis=0)).reindex(days).fillna(0); r = r.reindex(index=days, columns=held.columns).fillna(0)          # the share of the account held over each day
    R = (d.ret.groupby(level="day").mean() * size).reindex(days).fillna(0); after = held.shift(-1).fillna(0); before = held.mul(1 + r).div(1 + R, axis=0); order = (after - before).abs()
    still = (after - held).abs(); charged = float((d.turn.unstack("coin").mul(size / n, axis=0)).sum().sum()); yrs = len(days) / 365
    out = {"money traded a year, times the account": {"every strategy's own trades": round(charged / yrs, 1), "x 82 %, as finding 11 charges": round(.82 * charged / yrs, 1), "one order a coin a day, really": round(float(order.sum().sum()) / yrs, 1), "the same without following the price's drift": round(float(still.sum().sum()) / yrs, 1), "one order a coin, those under 10 USD at 1,000 USD left out": round(float(order.where(order > .01).sum().sum()) / yrs, 1)}, "really / charged": round(float(order.sum().sum()) / charged, 3)}
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(B.job, [(n_, l) for n_ in B.S for l in (False, True)]))
    X = {l: pd.DataFrame({q[0]: q[2].groupby("day").my_ret.mean() for q in res[int(l)::2]}).fillna(0) for l in (False, True)}; vol = X[False].std()
    out["the 5 rebuilt strategies, equal risk, engine costs"] = {("one hour late" if l else "at the close"): {"sharpe": B.sh((v / vol).mean(axis=1)), "by year": {int(y): B.sh(g) for y, g in (v / vol).mean(axis=1).groupby(v.index.year)}} for l, v in X.items()}
    df = (X[True] / vol).mean(axis=1) - (X[False] / vol).mean(axis=1); out["the hour's difference, t"] = round(float(df.mean() / df.std() * len(df) ** .5), 2)
    print(json.dumps(out, indent=1)); (T.Path(__file__).parent / "orders.json").write_text(json.dumps(out, indent=1) + "\n")
