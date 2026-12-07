import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["fc"] = b["forecast"].fillna(0)
            for L in [20, 60, 120, 250]:
                b[f"d{L}"] = b["close"] / b["close"].rolling(L, min_periods=L).max() - 1
            # age of prior peak: days since the max of prior 250 closes (excluding today), when close clears it
            c = b["close"].values
            age = np.full(len(b), np.nan); clr = np.full(len(b), np.nan)
            for i in range(60, len(b)):
                lo = max(0, i - 250)
                prior = c[lo:i]
                j = int(np.argmax(prior))
                age[i] = i - (lo + j)
                clr[i] = c[i] / prior[j] - 1
            b["peak_age"] = age; b["clear"] = clr
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["i"] = np.arange(len(b))
            for h in [5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # book gain by dist60 bucket on regime days
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["g"] = R["pos"] * R["r1"]
    R["db"] = pd.qcut(R["d60"], 4, duplicates="drop")
    out["regime days by d60 quartile: book gain, hold, share in pos"] = R.groupby("db", observed=True).agg(
        n=("g", "size"), gain_bps=("g", lambda x: x.mean()*1e4), hold_bps=("r1", lambda x: x.mean()*1e4),
        in_pos=("pos", lambda x: (x > 0).mean()))
    res = []
    for h in [5, 10, 20]:
        G = B[(B["i"] % h == 0) & B[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(G.groupby("coin")[f"f{h}"].mean())
        Gr = G[G["inreg"]]
        for feat in ["d20", "d60", "d120", "d250"]:
            d = Gr[[feat, "ex"]].dropna()
            lr = stats.linregress(d[feat], d["ex"])
            res.append({"h": h, "feat": feat, "n": len(d), "slope": lr.slope, "t": lr.slope/lr.stderr})
        # peak age among clearances (close above prior 250d max)
        d = Gr[Gr["clear"] > 0][["peak_age", "ex"]].dropna()
        if len(d) > 10:
            lr = stats.linregress(d["peak_age"], d["ex"])
            res.append({"h": h, "feat": "peak_age|clear", "n": len(d), "slope": lr.slope, "t": lr.slope/lr.stderr})
        # without BTC/ETH
        d = Gr[~Gr["coin"].isin(["BTCUSD", "ETHUSD"])][["d60", "ex"]].dropna()
        lr = stats.linregress(d["d60"], d["ex"])
        res.append({"h": h, "feat": "d60 exBTCETH", "n": len(d), "slope": lr.slope, "t": lr.slope/lr.stderr})
    out["slopes rising calm grid"] = pd.DataFrame(res)
    G = B[(B["i"] % 5 == 0) & B["f5"].notna()].copy()
    G["ex"] = G["f5"] - G["coin"].map(G.groupby("coin")["f5"].mean())
    Gr = G[G["inreg"]]
    def sl(d):
        d = d[["d60", "ex"]].dropna()
        if len(d) < 8: return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan})
        lr = stats.linregress(d["d60"], d["ex"])
        return pd.Series({"n": len(d), "slope": lr.slope, "t": lr.slope/lr.stderr})
    out["d60 5d slope by coin"] = Gr.groupby("coin").apply(sl)
    out["d60 5d slope by year"] = Gr.groupby("year").apply(sl)
    Gr = Gr.copy(); Gr["db"] = pd.qcut(Gr["d60"], 5, duplicates="drop")
    out["5d excess by d60 quintile"] = Gr.groupby("db", observed=True)["ex"].agg(["size", "mean", "median"])
    # other regimes for comparison
    G["reg"] = G["regime_trend"] + "_" + G["regime_agitation"]
    out["d60 5d slope by regime"] = G.groupby("reg").apply(sl)
    return out
