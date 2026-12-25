"""Looks 3, 4, 5, 7 on the coins of the time (RUN.md): the 60 most traded dollar perpetuals of Binance over the 90 days before each quarter, dead ones in.   VENV_PYTHON -W ignore later/time_coins.py   -> later/tables/time_coins.json, rows.csv.gz
Why this can't leak: a quarter's coins and its nine signs use days before its first day, a CoinMarketCap page dated before it, open contracts of a month before; the gain is the quarter's own. A coin that stops keeps its last price."""
import json, re, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]; D = Path("/root/later"); D1 = pd.Timedelta("1D")
NOT = {"BTCDOM", "DEFI", "BLUEBIRD", "FOOTBALL", "USDC", "BZ", "CL", "CRCL", "EWY", "INTC", "MSTR", "NVDA", "TSLA", "XAG", "XAU"}; END = pd.Timestamp("2026-08-31"); YS = (2022, 2023, 2024, 2025, 2026)
base = lambda p: p[:-4].removeprefix("1000000").removeprefix("1000")
import exchanges as EX
P, S, F = (EX.read(n, D) for n in ("perp", "spot", "funding")); OI = pd.read_pickle(D / "open.pkl"); keep = [p for p in P["close"] if base(p) not in NOT]; C, V = P["close"][keep], P["value"][keep]; assert C.index.max() <= END
SV = S["value"].T.groupby([base(p) for p in S["value"]]).sum(min_count=1).T; first = {p: pd.Timestamp(min(v.values())) for p, v in json.loads((D / "first.json").read_text()).items()}; pages = {pd.Timestamp(k): v for k, v in json.loads((D / "supply.json").read_text()).items()}; born = C.apply(pd.Series.first_valid_index)
for c, d in EX.RENAMED["perp"].items(): first[c[:-4] + "OLDUSDT"], first[c] = first[c], pd.Timestamp(d)
def page(q): return max(d for d in pages if d < q)
def find(p, d):
    """The coin of a page: same ticker, and a price within 10 % of the perpetual's that day."""
    k = C[p].get(d); f = 1000 if p.startswith("1000") and not p.startswith("1000000") else 1e6 if p.startswith("1000000") else 1
    for c in pages[d]:
        if c["symbol"].upper() == base(p) and c["price"] and (k is None or pd.isna(k) or abs(c["price"] * f / k - 1) < .1): return c
rows = []
for q in pd.date_range("2022-01-01", "2026-07-01", freq="QS"):
    v = V[q - 90 * D1:q - D1]; ok = [p for p in C if born[p] is not None and born[p] <= q - 90 * D1 and pd.notna(V.at[q - D1, p])]; L = v[ok].sum().nlargest(60).index; e = min(q + pd.offsets.QuarterEnd(0), END); d0 = page(q); d1 = max(d for d in pages if d <= d0 - 360 * D1); m1 = q - pd.DateOffset(months=1)
    for p in L:
        c = C[p]; a = c[q - D1]; z = c[q:e].dropna(); g = z.iloc[-1] / a - 1 if len(z) else 0.; now, was = find(p, d0), None
        if now: was = next((x for x in pages[d1] if x["slug"] == now["slug"]), None)
        yr = c[q - 365 * D1:q - D1]; pv, sv = float(v[p].sum()), float(SV[base(p)][q - 90 * D1:q - D1].sum()) if base(p) in SV else 0.; w = now["circulatingSupply"] * now["price"] if now and now["circulatingSupply"] else np.nan; cap = (now.get("maxSupply") or now.get("totalSupply")) if now else None; b = C["BTCUSDT"]; f = F[p][q - 90 * D1:q - D1] if p in F else pd.Series(dtype=float)
        rows.append({"q": q, "coin": p, "gain": g, "stopped": bool(len(z) == 0 or z.index[-1] < e - 3 * D1), "age": (q - first[p]).days, "new supply 12 m": now["circulatingSupply"] / was["circulatingSupply"] - 1 if now and was and was["circulatingSupply"] else np.nan, "share out": min(now["circulatingSupply"] / cap, 1.) if cap and now["circulatingSupply"] else np.nan, "perp part": pv / (pv + sv), "open to worth": OI[p].get(m1, np.nan) / w if p in OI else np.nan,
            "funding 90 d": f.sum() if f.notna().sum() > 60 else np.nan, "gain on BTC 365 d": a / yr.iloc[0] / (b[q - D1] / b[q - 365 * D1]) - 1 if len(yr) and pd.notna(yr.iloc[0]) and born[p] <= q - 365 * D1 else np.nan, "under its top": a / P["high"][p][q - 365 * D1:q - D1].max() - 1, "traded to worth": (pv + sv) / 90 / w})
R = pd.DataFrame(rows); SG = list(R.columns[4:]); btc = R[R.coin == "BTCUSDT"].set_index("q").gain; R["btc"] = R.q.map(btc); R["avg"] = R.groupby("q").gain.transform("mean"); R["y"] = R.q.dt.year; R.to_csv(HERE / "tables/rows.csv.gz", index=False, float_format="%.5g")
out = {"coin-quarters": len(R), "coins": int(R.coin.nunique()), "stopped in the quarter": int(R.stopped.sum()), "signs known, share": {s: round(float(R[s].notna().mean()), 2) for s in SG}}; print(out)
# the year of the 60 coins of each 1 January
def year(y):
    q = pd.Timestamp(f"{y}-01-01"); L = R[(R.q == q)].coin; e = min(pd.Timestamp(f"{y}-12-31"), END); g = pd.Series({p: C[p][q:e].dropna().iloc[-1] / C[p][q - D1] - 1 for p in L}) * 100; b = g["BTCUSDT"]; g = g.drop("BTCUSDT").sort_values(); return {"coins": len(g), "BTC": b, "average": g.mean(), "middle coin": g.median(), "average without the 3 best": g[:-3].mean(), "above BTC, of 100": 100 * (g > b).mean(), "at least doubled": int((g > 100).sum()), "best 3": ", ".join(f"{base(p)} {x:.0f}" for p, x in g[-3:][::-1].items())}
W = pd.DataFrame({y: year(y) for y in YS}); print("The 59 other coins of 1 January, bought once, % over the year\n", W.map(lambda x: round(x, 0) if isinstance(x, float) else x).to_string()); out["the year of 1 January's coins"] = json.loads(W.map(lambda x: round(x, 1) if isinstance(x, float) else x).to_json())
# by quarter
Q = R[R.coin != "BTCUSDT"].groupby("q").agg(average=("gain", "mean"), middle=("gain", "median"), btc=("btc", "first"), above=("gain", "size")); Q["above"] = R[R.coin != "BTCUSDT"].groupby("q").apply(lambda x: (x.gain > x.btc).mean()); print("By quarter, %\n", (100 * Q).round(0).T.to_string()); out["by quarter, %"] = json.loads((100 * Q).round(1).set_axis(Q.index.astype(str)).to_json(orient="index"))
# by age
R["ages"] = pd.cut(R.age, [0, 365, 1095, 1825, 9999], labels=["under 1 year", "1 to 3", "3 to 5", "over 5"]); X = R[R.coin != "BTCUSDT"]; A = {}
for n, x in X.groupby("ages"): A[n] = {y: f"{100 * (z.gain - z.avg).mean():+.1f} ({100 * (z.gain - z.avg).std() / len(z) ** .5:.1f}), {len(z)}" for y, z in x.groupby("y")}
print("By age: gain a quarter against the average coin, % (error, coin-quarters)\n", pd.DataFrame(A).T.to_string()); out["by age"] = A
# signs
def link(x, s): z = x[[s, "gain"]].dropna(); return z.rank().corr().iloc[0, 1] if len(z) >= 20 else np.nan
K = pd.DataFrame({s: X.groupby("q").apply(lambda x: link(x, s)) for s in SG}); T = K.groupby(K.index.year).mean().T; T["all"] = K.mean(); T["t"] = K.mean() / (K.std() / K.notna().sum() ** .5); T["quarters above 0"] = [f"{int((K[s] > 0).sum())} of {int(K[s].notna().sum())}" for s in SG]
g = np.random.default_rng(0); big = []
for _ in range(200):
    Z = X.copy(); Z["gain"] = Z.groupby("q").gain.transform(lambda v: g.permutation(v.to_numpy())); k = pd.DataFrame({s: Z.groupby("q").apply(lambda x: link(x, s)) for s in SG}); big.append(((k.groupby(k.index.year).mean().abs()).to_numpy().ravel(), (k.mean() / (k.std() / k.notna().sum() ** .5)).abs().max()))
lim = float(np.nanquantile(np.concatenate([b[0] for b in big]), .95)); real = np.abs(T[list(YS)].to_numpy()); print("Signs: link of ranks with the next quarter's gain\n", T.round(2).to_string()); print(f"a yearly link beyond {lim:.2f} comes 5 times in 100 by shuffling: {int((real > lim).sum())} of {int((~np.isnan(real)).sum())} cells here; largest |t| of nine by shuffling, middle and 95th:", np.round(np.quantile([b[1] for b in big], [.5, .95]), 1))
out["signs"] = json.loads(T.round(3).to_json(orient="index")); out["shuffled"] = {"yearly link beyond": round(lim, 3), "cells beyond here": int((real > lim).sum()), "cells": int((~np.isnan(real)).sum()), "largest t of nine, 95th": round(float(np.quantile([b[1] for b in big], .95)), 2)}; out["links between signs"] = json.loads(X[SG].rank().corr().round(2).to_json()); print(X[SG].rank().corr().round(2).to_string())
(HERE / "tables/time_coins.json").write_text(json.dumps(out, indent=1) + "\n")
