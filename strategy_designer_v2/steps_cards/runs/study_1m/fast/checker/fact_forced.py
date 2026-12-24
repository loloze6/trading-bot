"""B35: in the shared falls, does more come back when more was sold by force? Made again at MY moments (falls_moments.pkl) with my own readings of the records.
  CACHE=DIR VENV_PYTHON -W ignore fact_forced.py    -> fact_forced.json     (first: forced_fetch.py)
FORCED PART of the 24 hours before a fall is known: Kraken Futures, closed by force over traded; Bitfinex, longs closed by force over traded; their mean rank (ranks inside 2019-21 and 2022-26 apart). AND A GAUGE THE AUTHOR DID NOT USE: open positions on Binance's perpetuals, how much of them was gone in the 24 h (middle of up to ten large coins): positions closed, by force or in fear, on the largest place.
Link = rank correlation with the average coin's gain of the next 24 h, bought an hour later, once the fall's size (and agitation: mean |hourly move| of the 24 h beside its 30 days) is taken out by ranks. Luck: gains dealt again 5,000 times inside each year.
HOLDS (not shown) if the author's gauge gives under 2 in 100 of luck in neither direction and the new gauge is not above 0 with luck under 2.5 in 100. A YES WAS HIDDEN if it is, and above 0 to 2021 and since. Also read: first 4 hours; the 2 ends (largest tenth); falls told apart by forced or not.
Why this can't leak: gauges end when the fall is known; the gain begins an hour later; ranks compare finished falls (a study of why)."""
import json, os; from pathlib import Path
import numpy as np, pandas as pd
from falls_moments import C, gains, h, spot
D = C / "ff"; T = pd.read_pickle(C / "falls_moments.pkl")[0]; g = np.random.default_rng(0)
from fact_hot import binance; from moving_fetch import OURS
S = spot()[0]; N = binance(OURS).rename(columns={"1000PEPE": "PEPE"})["2021-12-01":]; J = [c for c in N if c in S]; k_ = S.loc[:"2021-11-30 23:00", J].ffill(limit=6).iloc[-1] / N[J].iloc[0]; Q = pd.concat([S.loc[:"2021-11-30 23:00", J], N.mul(k_.reindex(N.columns).fillna(1.))]).asfreq("h")      # our coins: spot to 2021-11, the perpetual after, joined at one price
O = {"falls": len(T)}; X = pd.DataFrame(index=T)
for k in (24, 4): X[f"after {k}"] = gains(Q, T, None, k).mean(axis=1).reindex(T)
F = Q.ffill(limit=6); a = Q.pct_change(fill_method=None).abs(); X["size"] = -np.nanmean(F.reindex(T).to_numpy() / F.shift(24).reindex(T).to_numpy() - 1, axis=1); X["agitation"] = np.nanmean((a.rolling(24).mean() / a.rolling(720, min_periods=600).mean()).reindex(T).to_numpy(), axis=1)
K = pd.read_pickle(D / "kraken.pkl"); PX = Q.rename(columns={"BTC": "XBT"})
def usd(kind):
    o = pd.DataFrame({s: v for (s, k), v in K.items() if k == kind and s[:2] == "PI"}).sum(axis=1)[:"2022-03-31 23:00"]; n = pd.DataFrame({s[3:-3]: v for (s, k), v in K.items() if k == kind and s[:2] == "PF"}); c = [x for x in n if x in PX]; return pd.concat([o, (n[c] * PX[c].reindex(n.index).ffill()).sum(axis=1)["2022-04-01":]])
L, V = usd("liquidation-volume"), usd("trade-volume"); w = lambda s, t: float(s[t - h(24):t - h(1)].sum()); X["Kraken"] = [w(L, t) / w(V, t) if t - h(24) >= L.index[0] and w(V, t) > 0 else np.nan for t in T]
B = json.loads((D / "bfx.json").read_text()) if (D / "bfx.json").exists() else {}; X["Bitfinex"] = [B[str(t)]["long"] / B[str(t)]["traded"] if str(t) in B and B[str(t)]["traded"] else np.nan for t in T]; O["falls read on Bitfinex"] = int(X.Bitfinex.notna().sum())
def gone(t):
    o = []
    for c in "BTC ETH XRP LTC ADA LINK DOGE SOL AVAX DOT".split():
        s = [pd.read_pickle(f) for d in (1, 0) for f in [D / f"oi_{c}_{(t - d * pd.Timedelta('1D')).date()}.pkl"] if f.exists()]; s = [v for v in s if v is not None]
        if len(s) == 2: v = pd.concat(s).sort_index(); v = v[~v.index.duplicated()]; v = v[v > 0]; e, b = v[:t], v[:t - h(24)]; e = e[e.index > t - h(1)]; b = v[(v.index > t - h(25)) & (v.index <= t - h(23))]; (o.append(1 - e.iloc[-1] / b.iloc[-1]) if len(e) and len(b) else None)
    return float(np.median(o)) if o else np.nan
X["Binance, positions gone"] = [gone(t) if t >= pd.Timestamp("2020-09-02") else np.nan for t in T]
era = np.where(T >= "2022-04-01", 2, np.where(T >= "2022", 1, 0)); X["both"] = pd.concat([X[c].groupby(np.where(T >= "2022", 1, 0) if c == "Bitfinex" else era).rank(pct=True) for c in ("Kraken", "Bitfinex")], axis=1).mean(axis=1)
X["all three"] = pd.concat([X["both"], X["Binance, positions gone"].groupby(era).rank(pct=True)], axis=1).dropna().mul([2 / 3, 1 / 3]).sum(axis=1).reindex(T)      # added after a first reading of the three alone
r_ = (L.rolling(24).sum() / V.rolling(24).sum()).shift(1); r_ = r_[r_.index.hour == 0]; O["Kraken, of 100 traded, closed by force: middle of all days"] = round(100 * float(r_.median()), 2)
def out(v, Z): A = np.column_stack([np.ones(len(v)), *Z]); return v - A @ np.linalg.lstsq(A, v, rcond=None)[0]
def link(x, y, ctl, m=slice(None), n=5000):
    d = X.loc[m, [x, y, *ctl]].dropna(); r = d.rank().to_numpy(); Z = [r[:, i] for i in range(2, r.shape[1])]; p, q = out(r[:, 0], Z), out(r[:, 1], Z); k = float(np.corrcoef(p, q)[0, 1]); yr = d.index.year.to_numpy(); hit = []
    for _ in range(n):
        z = q.copy()
        for y_ in set(yr): i = np.flatnonzero(yr == y_); z[i] = q[g.permutation(i)]
        hit.append(np.corrcoef(p, z)[0, 1])
    return [round(k, 2), len(d), round(100 * float(np.mean(np.array(hit) >= k)), 1)]
O["the fall, middle: 24 h before %, after 24 h % (mean, error)"] = [round(100 * float(X["size"].median()), 1), round(100 * float(X["after 24"].mean()), 2), round(100 * float(X["after 24"].std() / X["after 24"].count() ** .5), 2)]
O["the part, of 100: middle, largest tenth"] = {c: [round(100 * float(X[c].quantile(q)), 2) for q in (.5, .9)] for c in ("Kraken", "Bitfinex", "Binance, positions gone")}; O["links between gauges"] = {f"{a_} - {b_}": round(float(X[[a_, b_]].corr("spearman").iloc[0, 1]), 2) for a_, b_ in (("Kraken", "Bitfinex"), ("Kraken", "Binance, positions gone"), ("Bitfinex", "Binance, positions gone"))}
for c in ("both", "all three", "Kraken", "Bitfinex", "Binance, positions gone"):
    O[f"link [r, falls, as large by luck of 100], {c}"] = {"plain": link(c, "after 24", []), "same size": link(c, "after 24", ["size"]), "same size and agitation": link(c, "after 24", ["size", "agitation"]), "to 2021": link(c, "after 24", ["size", "agitation"], T < "2022"), "since 2022": link(c, "after 24", ["size", "agitation"], T >= "2022"), "first 4 hours": link(c, "after 4", ["size", "agitation"])}
    d = X[[c, "after 24"]].dropna(); q = pd.qcut(d[c].rank(method="first"), 4, labels=False); O[f"next 24 h, %, by fourths from least to most, {c}"] = [[round(100 * float(v.mean()), 2), round(100 * float(v.std() / len(v) ** .5), 2)] for _, v in d["after 24"].groupby(q)]
d = X[["both", "after 24", "size"]].dropna(); q = pd.qcut(d["both"].rank(method="first"), 3, labels=False); O["thirds by both: fall %, next 24 h %, error, up, falls"] = [[round(-100 * float(v["size"].mean()), 1), round(100 * float(v["after 24"].mean()), 2), round(100 * float(v["after 24"].std() / len(v) ** .5), 2), int((v["after 24"] > 0).sum()), len(v)] for _, v in d.groupby(q)]
O["size alone"] = link("size", "after 24", [])
for k, v in O.items(): print(k, json.dumps(v))
Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
