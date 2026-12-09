def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    coinmean = {}
    rows = []
    for coin, ws in bars.items():
        allr = {h: [] for h in (10, 20)}
        for w, df in ws.items():
            c = df["close"].values
            for h in (10, 20):
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        coinmean[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            tr = df["regime_trend"].values
            n = len(c)
            # age: days since falling began, counted inside window (falling run length so far)
            run = np.zeros(n, dtype=int)
            for i in range(n):
                run[i] = (run[i-1] + 1) if (i > 0 and tr[i] == "falling") else (1 if tr[i] == "falling" else 0)
            # if window starts falling, age is unknown-left-censored
            cens = np.zeros(n, dtype=bool)
            if n and tr[0] == "falling":
                j = 0
                while j < n and tr[j] == "falling":
                    cens[j] = True; j += 1
            for i in range(10, n, 5):  # 5-day grid for more cases (overlap at 10d noted)
                if tr[i] != "falling":
                    continue
                d = dict(coin=coin, w=w, day=str(df.loc[i, "timestamp"])[:10], yr=str(df.loc[i, "timestamp"])[:4],
                         r10p=c[i]/c[i-10]-1, age=run[i]-1, cens=cens[i], agit=df.loc[i, "regime_agitation"],
                         grid10=(i % 10 == 0))
                for h in (10, 20):
                    d[f"f{h}"] = (c[i+h]/c[i]-1-coinmean[coin][h]) if i+h < n else np.nan
                    d[f"t{h}"] = (c[i+h]/c[i]-1) if i+h < n else np.nan
                rows.append(d)
    X = pd.DataFrame(rows)
    X = X[~X["cens"]]
    def tday(g, col):
        g = g.dropna(subset=[col])
        s = g.groupby("day")[col].sum(); cnt = g.groupby("day")[col].count()
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        D = len(dev)
        se = np.sqrt(D/(D-1) * (dev**2).sum()) / len(g) if D > 1 else np.nan
        return m, m/se if se else np.nan, len(g), D
    def summ(g):
        r = {}
        for col in ("f10", "f20", "t10"):
            m, t, k, D = tday(g, col)
            r[f"{col} mean%"] = 100*m; r[f"{col} t"] = t
        r["n"] = len(g); r["days"] = g["day"].nunique()
        return pd.Series(r)
    G = X[X["grid10"]]
    out = {}
    out["uncensored grid10 cases"] = len(G)
    G = G.copy()
    G["ageb"] = pd.cut(G["age"], [-1, 10, 25, 50, 100, 2000])
    G["dir"] = np.where(G["r10p"] > 0, "rise", "fall")
    out["age x dir (grid10)"] = G.groupby(["ageb", "dir"]).apply(summ)
    Y = G[(G["age"] <= 40)]
    Y = Y.copy()
    Y["r10q"] = pd.qcut(Y["r10p"], 3, labels=["low", "mid", "high"])
    out["young<=40: past10 terciles"] = Y.groupby("r10q").apply(summ)
    out["young<=40 rise: by year"] = Y[Y["r10p"] > 0].groupby("yr").apply(summ)
    out["young<=40 rise: by agitation"] = Y[Y["r10p"] > 0].groupby("agit").apply(summ)
    out["young<=40 rise: by coin"] = Y[Y["r10p"] > 0].groupby("coin").apply(summ)
    X5 = X.copy()
    X5["young"] = np.where(X5["age"] <= 40, "young", "old")
    X5["dir"] = np.where(X5["r10p"] > 0, "rise", "fall")
    out["5d grid: young x dir"] = X5.groupby(["young", "dir"]).apply(summ)
    cr = {}
    for k, g in X5.dropna(subset=["f10"]).groupby("young"):
        rr, p = stats.spearmanr(g["r10p"], g["f10"]); cr[k] = pd.Series({"rho": rr, "n": len(g)})
    out["5d grid spearman past10 vs fwd10"] = pd.DataFrame(cr).T
    return out
