def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allret.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allret))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            h = b["high"].astype(float).values; l = b["low"].astype(float).values
            n = len(b)
            r1 = np.full(n, np.nan); r1[1:] = c[1:] / c[:-1] - 1
            sd = pd.Series(r1).rolling(60, min_periods=20).std().shift(1).values
            f1 = np.full(n, np.nan); f1[:-1] = c[1:] / c[:-1] - 1
            f2 = np.full(n, np.nan); f2[:-2] = c[2:] / c[:-2] - 1
            rng = h - l
            loc = np.where(rng > 0, (h - c) / np.where(rng > 0, rng, 1), np.nan)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                if b["regime_trend"].iat[i] == "choppy" and b["regime_agitation"].iat[i] == "agitated" and r1[i] < 0:
                    rows.append(dict(coin=coin, w=w, year=ts.iat[i].year, day=ts.iat[i].normalize(),
                                     loc=loc[i], z=r1[i] / sd[i] if sd[i] > 0 else np.nan,
                                     ex1=f1[i] - mu, ex2=f2[i] - 2 * mu))
    d = pd.DataFrame(rows).dropna(subset=["ex1", "loc", "z"])
    d["depth"] = -d["z"]
    out = {}
    def clus(df, xs, y="ex1"):
        df = df.dropna(subset=xs + [y])
        X = np.column_stack([np.ones(len(df))] + [df[x].values for x in xs])
        Y = df[y].values
        XtX = np.linalg.inv(X.T @ X); beta = XtX @ X.T @ Y; e = Y - X @ beta
        meat = np.zeros((X.shape[1], X.shape[1]))
        for _, idx in df.reset_index(drop=True).groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = df["day"].nunique(); k = X.shape[1]; N = len(df)
        V = XtX @ meat @ XtX * G / (G - 1) * (N - 1) / (N - k)
        se = np.sqrt(np.diag(V))
        return pd.Series({f"b_{x}": beta[j + 1] for j, x in enumerate(xs)} | {f"t_{x}": beta[j + 1] / se[j + 1] for j, x in enumerate(xs)} | {"n": N, "days": G})
    out["clustered: depth alone ex1"] = clus(d, ["depth"])
    out["clustered: loc alone ex1"] = clus(d, ["loc"])
    out["clustered: depth+loc ex1"] = clus(d, ["depth", "loc"])
    out["clustered: depth alone ex2"] = clus(d, ["depth"], "ex2")
    d["dq"] = pd.qcut(d["depth"], 3, labels=["shallow", "mid", "deep"])
    out["depth tercile x year mean ex1"] = d.pivot_table(index="year", columns="dq", values="ex1", aggfunc="mean")
    out["depth tercile x year n"] = d.pivot_table(index="year", columns="dq", values="ex1", aggfunc="size")
    out["depth tercile x coin mean ex1"] = d.pivot_table(index="coin", columns="dq", values="ex1", aggfunc="mean")
    deep = d[d["dq"] == "deep"]
    out["within deep tercile: loc slope"] = clus(deep, ["loc"])
    d["wnum"] = d["w"].str[1:].astype(int)
    d["half"] = np.where(d["wnum"] <= 13, "w<=13", "w>13")
    out["depth slope by half"] = pd.DataFrame({h: clus(g, ["depth"]) for h, g in d.groupby("half")}).T
    return out
