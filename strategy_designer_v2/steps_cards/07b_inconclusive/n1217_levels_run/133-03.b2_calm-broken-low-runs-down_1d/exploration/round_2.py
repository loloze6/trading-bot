def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def drift(coin, h):
        rs = []
        for w, df in bars[coin].items():
            c = df["close"].values
            for i in range(0, len(c) - h, h):
                rs.append(c[i + h] / c[i] - 1)
        return np.mean(rs)
    def tday(s, keys):
        z = pd.DataFrame({"v": s, "k": keys}).dropna()
        if len(z) < 2:
            return pd.Series({"n": len(z), "days": z["k"].nunique(), "mean": z["v"].mean() if len(z) else np.nan, "t": np.nan})
        m = z["v"].mean()
        dev = (z["v"] - m).groupby(z["k"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(z)
        return pd.Series({"n": len(z), "days": z["k"].nunique(), "mean": m, "t": m / se if se > 0 else np.nan})
    rows = []
    for coin in bars:
        d10 = drift(coin, 10); d20 = drift(coin, 20); d5 = drift(coin, 5)
        for w, df in bars[coin].items():
            df = df.reset_index(drop=True)
            c = df["close"].values; lo = df["low"].values; f = df["forecast"].values
            n = len(df)
            # swing lows: low[p] is min of p-2..p+2
            piv = np.zeros(n, bool)
            for p in range(2, n - 2):
                if lo[p] == lo[p-2:p+3].min():
                    piv[p] = True
            for g in range(0, n, 10):
                for mode in ("level", "drop"):
                    idx = []
                    for i in range(g, min(g + 10, n)):
                        if mode == "level" and f[i] <= -2:
                            idx.append(i)
                        if mode == "drop" and i > 0 and f[i] - f[i-1] <= -2:
                            idx.append(i)
                    if not idx:
                        continue
                    i = idx[0]
                    # recompute level: pivots p with i-90 <= p-2 and p+2 <= i-1
                    ps = [p for p in range(max(2, i - 90), i - 2) if piv[p] and lo[p] >= c[i]]
                    N = np.nan; depth = np.nan
                    if ps:
                        L = min(lo[p] for p in ps)
                        N = sum(1 for p in range(max(2, i - 90), i - 2) if piv[p] and abs(lo[p] / L - 1) <= 0.02)
                        depth = (L - c[i]) / L
                    r = {"mode": mode, "coin": coin, "window": w, "fc": f[i], "N": N, "depth": depth,
                         "dayk": str(pd.Timestamp(df["timestamp"].iloc[i]).floor("D").value)}
                    r["x5"] = -(c[i+5]/c[i]-1-d5) if i + 5 < n else np.nan
                    r["x10"] = -(c[i+10]/c[i]-1-d10) if i + 10 < n else np.nan
                    r["x20"] = -(c[i+20]/c[i]-1-d20) if i + 20 < n else np.nan
                    rows.append(r)
    d = pd.DataFrame(rows)
    out["by_mode"] = d.groupby("mode").apply(lambda g: pd.DataFrame({h: tday(g[h], g["dayk"]) for h in ("x5","x10","x20")}).T.stack()).T if False else \
        pd.concat({m: pd.DataFrame({h: tday(g[h], g["dayk"]) for h in ("x5","x10","x20")}).T for m, g in d.groupby("mode")})
    L = d[d["mode"] == "level"].copy()
    out["N_dist"] = L["N"].describe()
    L["Nb"] = pd.cut(L["N"], [0, 2, 3, 4, 100], labels=["<=2", "3", "4", "5+"])
    out["x10_by_N"] = L.groupby("Nb").apply(lambda g: tday(g["x10"], g["dayk"]))
    out["x20_by_N"] = L.groupby("Nb").apply(lambda g: tday(g["x20"], g["dayk"]))
    L["Db"] = pd.qcut(L["depth"].rank(method="first"), 3, labels=["shallow", "mid", "deep"])
    out["x10_by_depth"] = L.groupby("Db").apply(lambda g: tday(g["x10"], g["dayk"]))
    out["depth_by_tercile_mean"] = L.groupby("Db")["depth"].mean()
    out["spearman"] = pd.Series({"N_x10": stats.spearmanr(L["N"], L["x10"], nan_policy="omit")[0],
                                 "depth_x10": stats.spearmanr(L["depth"], L["x10"], nan_policy="omit")[0],
                                 "N_x20": stats.spearmanr(L["N"], L["x20"], nan_policy="omit")[0]})
    L["Nhi"] = np.where(L["N"] >= L["N"].median(), "N_high", "N_low")
    out["x10_N_x_depth"] = L.groupby(["Nhi", "Db"]).apply(lambda g: tday(g["x10"], g["dayk"]))
    return out
