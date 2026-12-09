def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    coinmean = {}
    for coin, ws in bars.items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, df in ws.items():
            c = df["close"].values
            for h in (5, 10, 20):
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        coinmean[coin] = {h: np.mean(v) if v else np.nan for h, v in allr.items()}
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            raw = df.get("debug_info.components.young_fall_rise.last_history_value")
            n = len(c)
            for i in range(0, n, 10):
                if df.loc[i, "regime_trend"] != "falling":
                    continue
                r10p = c[i] / c[i - 10] - 1 if i >= 10 else np.nan
                age = np.nan
                if raw is not None and i >= 10 and pd.notna(raw.iloc[i]) and r10p != 0 and raw.iloc[i] != 0:
                    wgt = raw.iloc[i] / (100 * r10p)
                    if wgt > 0:
                        age = 1 / wgt - 1
                d = dict(coin=coin, w=w, day=str(df.loc[i, "timestamp"])[:10], r10p=r10p, age=age,
                         agit=df.loc[i, "regime_agitation"], yr=str(df.loc[i, "timestamp"])[:4])
                for h in (5, 10, 20):
                    d[f"f{h}"] = (c[i + h] / c[i] - 1 - coinmean[coin][h]) if i + h < n else np.nan
                    d[f"t{h}"] = (c[i + h] / c[i] - 1) if i + h < n else np.nan
                rows.append(d)
    X = pd.DataFrame(rows)
    out = {}
    out["n cases, age known"] = f"{len(X)}, {X['age'].notna().sum()}"
    X["ageb"] = pd.cut(X["age"], [-1, 15, 40, 80, 150, 1000])
    def summ(g):
        r = {}
        for h in (5, 10, 20):
            v = g[f"f{h}"].dropna()
            r[f"ex{h} mean%"] = 100 * v.mean()
            r[f"ex{h} t"] = v.mean() / (v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 2 else np.nan
        r["tot10 mean%"] = 100 * g["t10"].mean()
        r["n"] = len(g)
        return pd.Series(r)
    out["all falling"] = summ(X).to_frame().T
    out["by age bucket"] = X.groupby("ageb").apply(summ)
    X["dir"] = np.where(X["r10p"] > 0, "after rise", np.where(X["r10p"] < 0, "after fall", "na"))
    out["by past10 sign"] = X.groupby("dir").apply(summ)
    X["young"] = np.where(X["age"] <= 40, "young<=40", np.where(X["age"] > 40, "old>40", "na"))
    out["young x dir"] = X.groupby(["young", "dir"]).apply(summ)
    out["by agitation"] = X.groupby("agit").apply(summ)
    out["by coin"] = X.groupby("coin").apply(summ)
    out["by year"] = X.groupby("yr").apply(summ)
    # graded: correlation of past 10d return with forward 10d excess, young vs old
    cr = {}
    for k, g in X.dropna(subset=["r10p", "f10"]).groupby("young"):
        rr, p = stats.spearmanr(g["r10p"], g["f10"])
        cr[k] = pd.Series({"spearman": rr, "p": p, "n": len(g)})
    out["corr past10 vs fwd10"] = pd.DataFrame(cr).T
    cr = {}
    for k, g in X.dropna(subset=["age", "f10"]).groupby("dir"):
        rr, p = stats.spearmanr(g["age"], g["f10"])
        cr[k] = pd.Series({"spearman age vs fwd10": rr, "p": p, "n": len(g)})
    out["corr age vs fwd10 by dir"] = pd.DataFrame(cr).T
    return out
