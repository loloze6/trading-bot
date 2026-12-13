def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    hs = [1, 3, 7, 14]
    rows = []
    for coin, wins in bars.items():
        allr = {h: [] for h in hs}
        for w, b in wins.items():
            c = b["close"].values
            for h in hs:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift = {h: (np.mean(allr[h]) if allr[h] else np.nan) for h in hs}
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            s = pd.Series(c)
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            r5 = s.pct_change(5).values
            r10 = s.pct_change(10).values
            r1 = s.pct_change(1).values
            for i in range(0, n - 7, 7):
                if not reg[i]:
                    continue
                d = {"coin": coin, "win": w, "r1": r1[i], "r5": r5[i], "r10": r10[i]}
                for h in hs:
                    if i + h < n:
                        d["x%d" % h] = c[i + h] / c[i] - 1 - drift[h]
                d["d1to7"] = c[i + 7] / c[i + 1] - 1 if i + 7 < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {"n_regime_cases": len(df)}

    def tt(x):
        x = pd.Series(x).dropna()
        return pd.Series({"n": len(x), "mean": x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})

    for p in ["r1", "r5", "r10"]:
        res = {}
        for h in ["x1", "x7", "x14", "d1to7"]:
            dd = df.dropna(subset=[p, h])
            lr = stats.linregress(dd[p], dd[h])
            res[h] = pd.Series({"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(dd)})
        out["slope_on_" + p] = pd.DataFrame(res).T
    d2 = df.dropna(subset=["r5"]).copy()
    d2["q"] = pd.qcut(d2["r5"], 3, labels=["fell", "mid", "rose"])
    for h in ["x1", "x7", "x14", "d1to7"]:
        out["by_r5_" + h] = d2.groupby("q")[h].apply(tt).unstack()
    fell = d2[d2["q"] == "fell"]
    out["fell_by_coin_x7"] = fell.groupby("coin")["x7"].apply(tt).unstack()
    out["all_regime_x7_by_coin"] = df.groupby("coin")["x7"].apply(tt).unstack()
    return out
