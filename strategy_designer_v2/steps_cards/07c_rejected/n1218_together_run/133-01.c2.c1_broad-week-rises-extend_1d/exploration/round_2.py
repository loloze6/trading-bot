def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            n = len(df)
            O = df[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in df.columns]].astype(float)
            year = pd.to_datetime(df["timestamp"]).dt.year
            for L in [3, 5]:
                Or = O / O.shift(L) - 1
                r = c / c.shift(L) - 1
                valid = Or.notna().sum(axis=1)
                up = (Or > 0).sum(axis=1) / valid.replace(0, np.nan)
                for h in [3, 5, 10]:
                    fwd = c.shift(-h) / c - 1
                    for i in range(0, n, h):
                        if i + h >= n or pd.isna(r.iloc[i]) or pd.isna(up.iloc[i]) or valid.iloc[i] < 3:
                            continue
                        rows.append(dict(coin=coin, win=w, L=L, h=h, ts=df["timestamp"].iloc[i],
                                         r=r.iloc[i], up=up.iloc[i], fwd=fwd.iloc[i],
                                         trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                         year=year.iloc[i]))
    X = pd.DataFrame(rows)
    X["drift"] = X.groupby(["coin", "L", "h"])["fwd"].transform("mean")
    X["ex"] = X["fwd"] - X["drift"]
    X["dir"] = np.sign(X["r"])
    X = X[X["dir"] != 0].copy()
    X["with"] = np.where(X["dir"] > 0, X["up"], 1 - X["up"])
    X["cont"] = X["ex"] * X["dir"]
    X["lone"] = 1 - X["with"]

    def tstat(g, col):
        g = g.dropna(subset=[col])
        N = len(g)
        if N < 5: return pd.Series(dict(n=N, mean=np.nan, t=np.nan, days=0))
        m = g[col].mean()
        s = (g[col] - m).groupby(g["ts"]).sum()
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / max(D - 1, 1)) / N
        return pd.Series(dict(n=N, mean=m, t=m / se if se > 0 else np.nan, days=D))

    out = {}
    X["lbin"] = pd.cut(X["lone"], [-0.01, 0.2, 0.5, 0.8, 1.01], labels=["broad", "mostwith", "mostagainst", "alone"])
    out["cont_by_L_h_lone"] = X.groupby(["L", "h", "lbin"]).apply(lambda g: tstat(g, "cont")).round(4)
    # graded: slope of cont on lone, per L,h
    res = []
    for (L, h), g in X.groupby(["L", "h"]):
        sl, ic, rr, p, se = __import__("scipy").stats.linregress(g["lone"], g["cont"])
        res.append(dict(L=L, h=h, slope=sl, t=sl / se, n=len(g)))
    out["slope_cont_on_lone"] = pd.DataFrame(res).round(4)
    A = X[(X["L"] == 5) & (X["h"] == 10) & (X["lone"] > 0.5)]
    out["lone_L5h10_trend"] = A.groupby("trend").apply(lambda g: tstat(g, "cont")).round(4)
    out["lone_L5h10_agit"] = A.groupby("agit").apply(lambda g: tstat(g, "cont")).round(4)
    out["lone_L5h10_year"] = A.groupby("year").apply(lambda g: tstat(g, "cont")).round(4)
    out["lone_L5h10_dir"] = A.groupby("dir").apply(lambda g: tstat(g, "cont")).round(4)
    B = X[(X["L"] == 5) & (X["h"] == 5) & (X["lone"] > 0.5)]
    out["lone_L5h5_coin"] = B.groupby("coin").apply(lambda g: tstat(g, "cont")).round(4)
    out["lone_L5h5_year"] = B.groupby("year").apply(lambda g: tstat(g, "cont")).round(4)
    # size of the lone move: abs r terciles among lone cases
    Cc = X[(X["L"] == 5) & (X["lone"] > 0.5)].copy()
    Cc["rq"] = Cc.groupby("h")["r"].transform(lambda s: pd.qcut(s.abs(), 3, labels=False, duplicates="drop"))
    out["lone_L5_by_size"] = Cc.groupby(["h", "rq"]).apply(lambda g: tstat(g, "cont")).round(4)
    return out
