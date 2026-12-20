def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = 10
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            ats = vol / tc.replace(0, np.nan)
            b["r1"] = c.pct_change()
            b["r3"] = c / c.shift(3) - 1
            b["tcx"] = tc / tc.shift(1).rolling(30, min_periods=20).mean() - 1
            b["atsx"] = ats.rolling(3).mean() / ats.rolling(30, min_periods=20).mean() - 1
            b["volx"] = vol / vol.shift(1).rolling(30, min_periods=20).mean() - 1
            b["sd20"] = b["r1"].rolling(20, min_periods=15).std()
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["dow"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    def summ(df, col="ex"):
        x = df[col].dropna()
        n = len(x)
        if n < 3: return pd.Series({"n": n, "mean": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(n))})
    out = {}
    out["grid by regime"] = G.groupby("reg").apply(summ)
    G2 = G.dropna(subset=["tcx", "atsx", "r3"]).copy()
    G2["r3s"] = np.sign(G2["r3"])
    G2["tc_hi"] = G2["tcx"] > 0
    G2["ats_lo"] = G2["atsx"] < 0
    out["grid by r3 sign, tc>norm, ats<norm"] = G2.groupby(["r3s", "tc_hi", "ats_lo"]).apply(summ)
    G2["rising"] = G2["regime_trend"] == "rising"
    out["grid crowd-up (r3>0,tc hi,ats lo) by trend"] = G2[(G2.r3s > 0) & G2.tc_hi & G2.ats_lo].groupby("regime_trend").apply(summ)
    out["grid large-trade (ats hi) & r3 by trend"] = G2[~G2.ats_lo].groupby(["regime_trend", "r3s"]).apply(summ)
    G2["atsq"] = pd.qcut(G2["atsx"], 5, labels=False, duplicates="drop")
    out["grid by atsx quintile (sign r3 x ex)"] = G2.assign(sx=G2["ex"] * G2["r3s"]).groupby("atsq").apply(lambda d: summ(d, "sx"))
    G2["tcq"] = pd.qcut(G2["tcx"], 5, labels=False, duplicates="drop")
    out["grid by tcx quintile (raw ex)"] = G2.groupby("tcq").apply(summ)
    # all-bars r3 quintile, by trend (signed)
    G2["r3q"] = pd.qcut(G2["r3"], 5, labels=False)
    out["grid by r3 quintile x trend"] = G2.groupby(["regime_trend", "r3q"]).apply(summ)["mean"].unstack()
    out["grid by r3 quintile x trend t"] = G2.groupby(["regime_trend", "r3q"]).apply(summ)["t"].unstack()
    # forecast cases on grid
    F = G[G["forecast"] > 0]
    out["grid forecast>0 vs rising fcst=0"] = pd.DataFrame({"fc>0": summ(F), "rising fc=0": summ(G[(G.forecast == 0) & (G.regime_trend == "rising")])})
    # daily book
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D, ignore_index=True)
    D["dow"] = pd.to_datetime(D["day"]).dt.dayofweek
    out["book daily by weekday"] = D.groupby("dow").apply(lambda d: summ(d, "book_return"))
    out["coin daily by weekday"] = D.groupby("dow").apply(lambda d: summ(d, "coin_return"))
    # next day after big 1d move by sd
    A2 = A.dropna(subset=["r1", "sd20", "fwd1"]).copy()
    A2["z"] = A2["r1"] / A2["sd20"]
    A2["zb"] = pd.cut(A2["z"], [-99, -2, -1, 1, 2, 99])
    out["next-1d after z move by agitation"] = A2.groupby(["regime_agitation", "zb"]).apply(lambda d: summ(d, "fwd1"))
    out["coins grid n"] = G.groupby("coin").size()
    return out
