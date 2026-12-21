def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    H = [2, 5, 10, 20]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            n = len(df)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in df.columns]
            O = df[[f"other_close_{k}" for k in oc]].astype(float)
            Or5 = O / O.shift(5) - 1
            r5 = c / c.shift(5) - 1
            valid = Or5.notna().sum(axis=1)
            up = (Or5 > 0).sum(axis=1) / valid.replace(0, np.nan)
            omean = Or5.mean(axis=1)
            year = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if i + h >= n or pd.isna(r5.iloc[i]) or pd.isna(up.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, ts=df["timestamp"].iloc[i],
                                     r5=r5.iloc[i], up=up.iloc[i], om=omean.iloc[i],
                                     fwd=fwd.iloc[i], trend=df["regime_trend"].iloc[i],
                                     agit=df["regime_agitation"].iloc[i], year=year.iloc[i],
                                     fc=df["forecast"].iloc[i]))
    X = pd.DataFrame(rows)
    # drift per coin per horizon over all grid returns
    X["drift"] = X.groupby(["coin", "h"])["fwd"].transform("mean")
    X["ex"] = X["fwd"] - X["drift"]
    X["dir"] = np.sign(X["r5"])
    X = X[X["dir"] != 0]
    X["with"] = np.where(X["dir"] > 0, X["up"], 1 - X["up"])
    X["cont"] = X["ex"] * X["dir"]  # continuation in coin's direction
    X["rel"] = X["r5"] - X["om"]

    def tstat(g, col):
        g = g.dropna(subset=[col])
        N = len(g)
        if N < 5: return pd.Series(dict(n=N, mean=np.nan, t=np.nan, days=0))
        m = g[col].mean()
        s = (g[col] - m).groupby(g["ts"]).sum()
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / max(D - 1, 1)) / N
        return pd.Series(dict(n=N, mean=m, t=m / se if se > 0 else np.nan, days=D))

    X["wbin"] = pd.cut(X["with"], [-0.01, 1/3, 2/3, 1.01], labels=["lone", "split", "broad"])
    out = {}
    out["cont_by_dir_with_h"] = X.groupby(["h", "dir", "wbin"]).apply(lambda g: tstat(g, "cont")).round(4)
    # tested idea's situation: rise and up>0.5
    S = X[(X["dir"] > 0) & (X["up"] > 0.5)]
    out["tested_by_h"] = S.groupby("h").apply(lambda g: tstat(g, "ex")).round(4)
    S10 = S[S["h"] == 10]
    out["tested10_trend"] = S10.groupby("trend").apply(lambda g: tstat(g, "ex")).round(4)
    out["tested10_agit"] = S10.groupby("agit").apply(lambda g: tstat(g, "ex")).round(4)
    out["tested10_year"] = S10.groupby("year").apply(lambda g: tstat(g, "ex")).round(4)
    out["tested10_coin"] = S10.groupby("coin").apply(lambda g: tstat(g, "ex")).round(4)
    # relative move: coin's 5d return minus others' mean; does it continue?
    for h in [2, 5, 10]:
        Y = X[X["h"] == h].copy()
        Y["rsign"] = np.sign(Y["rel"])
        Y["relcont"] = Y["ex"] * Y["rsign"]
        Y["relq"] = pd.qcut(Y["rel"], 5, labels=False, duplicates="drop")
        out[f"rel_quint_h{h}"] = Y.groupby("relq").apply(lambda g: tstat(g, "ex")).round(4)
        Y["upq"] = pd.cut(Y["up"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
        out[f"breadth_up_bins_h{h}"] = Y.groupby("upq").apply(lambda g: tstat(g, "ex")).round(4)
    return out
