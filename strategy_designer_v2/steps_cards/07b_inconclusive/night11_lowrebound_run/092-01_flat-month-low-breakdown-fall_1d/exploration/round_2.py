def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}; usual = {}
    for coin, ws in bars.items():
        for H in [5, 10]:
            rr = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - H, H)
                rr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rr); usual[(coin, H)] = np.std(rr, ddof=1)
        r30 = []
        for w, df in ws.items():
            c = df["close"].values
            idx = np.arange(0, len(c) - 30, 30)
            r30 += list(c[idx + 30] / c[idx] - 1)
        s30 = np.std(r30, ddof=1)
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi = c.rolling(30).max(); lo = c.rolling(30).min()
            pos = (c - (hi + lo) / 2) / ((hi - lo) / 2)
            ret30 = c / c.shift(30) - 1
            r1 = c.pct_change()
            ret30z60 = (ret30 - ret30.rolling(60, min_periods=20).mean()) / ret30.rolling(60, min_periods=20).std()
            n = len(df)
            for t in range(0, n, 5):
                if not (pos.iloc[t] <= -0.8) or np.isnan(ret30.iloc[t]):
                    continue
                rec = {"coin": coin, "win": w, "ret30": ret30.iloc[t], "z": abs(ret30.iloc[t]) / s30,
                       "z60": abs(ret30z60.iloc[t]), "inreg": df["regime"].iloc[t] == "mean_reversion",
                       "day": str(df["timestamp"].iloc[t])[:10], "year": str(df["timestamp"].iloc[t])[:4]}
                for H in [5, 10]:
                    if t + H < n:
                        f = c.iloc[t + H] / c.iloc[t] - 1
                        rec[f"u{H}"] = -(f - drift[(coin, H)]); rec[f"tot{H}"] = -f
                        rec[f"s{H}"] = rec[f"u{H}"] / usual[(coin, H)]
                rows.append(rec)
    d = pd.DataFrame(rows)
    def summ(g, col="u5"):
        x = g[col].dropna()
        if len(x) < 2: return pd.Series({"n": len(x), "mean": x.mean(), "t": np.nan, "days": len(x)})
        dd = (g.loc[x.index, col] - x.mean()).groupby(g.loc[x.index, "day"]).sum()
        se = np.sqrt((dd ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / se, "days": len(dd)})
    out = {}
    d["half"] = np.where(d["z"] <= d["z"].median(), "flatter", "deeper")
    out["half u5"] = d.groupby("half").apply(summ)
    out["half u10"] = d.groupby("half").apply(lambda g: summ(g, "u10"))
    out["half tot10"] = d.groupby("half").apply(lambda g: summ(g, "tot10"))
    f = d[d["half"] == "flatter"]
    out["flatter by year u10"] = f.groupby("year").apply(lambda g: summ(g, "u10"))
    out["flatter by coin u10"] = f.groupby("coin").apply(lambda g: summ(g, "u10"))
    out["flatter by window-half u10"] = f.assign(wh=np.where(f["win"].str[1:].astype(int) <= 14, "w1-w14", "w15-w18")).groupby("wh").apply(lambda g: summ(g, "u10"))
    out["spearman z vs u10"] = pd.Series(stats.spearmanr(d["z"], d["u10"], nan_policy="omit")[:2], index=["rho", "p"])
    d["z60q"] = pd.qcut(d["z60"], 4, labels=["flattest", "q2", "q3", "deepest"])
    out["by z60 quartile u10 (plan's standardisation)"] = d.groupby("z60q").apply(lambda g: summ(g, "u10"))
    d["zq"] = pd.qcut(d["z"], 4, labels=["flattest", "q2", "q3", "deepest"])
    out["strength by zq u10"] = d.groupby("zq")["s10"].mean()
    out["share in regime"] = d["inreg"].mean()
    return out
