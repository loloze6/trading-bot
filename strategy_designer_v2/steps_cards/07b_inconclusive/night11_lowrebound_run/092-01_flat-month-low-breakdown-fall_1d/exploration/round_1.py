def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    fc_vals = []
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for H in [3, 5, 10, 20]:
            rr = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - H, H)
                rr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rr) if rr else np.nan
            usual[(coin, H)] = np.std(rr, ddof=1) if len(rr) > 1 else np.nan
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
            mid = (hi + lo) / 2; half = (hi - lo) / 2
            pos = (c - mid) / half
            ret30 = c / c.shift(30) - 1
            vol = df["volume"]; vrel = vol / vol.rolling(30).mean()
            fc_vals += list(df.loc[df["regime"] == "mean_reversion", "forecast"].round(2))
            n = len(df)
            for t in range(0, n, 5):
                if not (pos.iloc[t] <= -0.8) or np.isnan(ret30.iloc[t]):
                    continue
                rec = {"coin": coin, "win": w, "t": t, "ret30": ret30.iloc[t],
                       "z": abs(ret30.iloc[t]) / s30, "vrel": vrel.iloc[t],
                       "day": str(df["timestamp"].iloc[t])[:10],
                       "year": str(df["timestamp"].iloc[t])[:4]}
                for H in [3, 5, 10, 20]:
                    if t + H < n:
                        f = c.iloc[t + H] / c.iloc[t] - 1
                        rec[f"u{H}"] = -(f - drift[(coin, H)])
                        rec[f"s{H}"] = rec[f"u{H}"] / usual[(coin, H)]
                        rec[f"tot{H}"] = -f
                rows.append(rec)
    d = pd.DataFrame(rows)
    def summ(g, col="u5"):
        x = g[col].dropna()
        dd = g.loc[x.index].groupby("day")[col].sum()
        n = len(x)
        t = x.mean() / (dd.std(ddof=1) * np.sqrt(len(dd)) / n) if len(dd) > 1 else np.nan
        return pd.Series({"n": n, "mean": x.mean(), "t": t, "strength": g.loc[x.index, col.replace("u", "s")].mean() if col.startswith("u") else np.nan})
    out = {}
    out["forecast values in regime"] = pd.Series(fc_vals).value_counts().head(10)
    out["all, by horizon"] = pd.DataFrame({H: summ(d, f"u{H}") for H in [3, 5, 10, 20]}).T
    out["total move by horizon"] = pd.DataFrame({H: summ(d, f"tot{H}") for H in [3, 5, 10, 20]}).T
    d["zq"] = pd.qcut(d["z"], 4, labels=["flattest", "q2", "q3", "deepest"])
    out["by |z30| quartile, u5"] = d.groupby("zq").apply(summ)
    out["by |z30| quartile, u10"] = d.groupby("zq").apply(lambda g: summ(g, "u10"))
    d["sign"] = np.where(d["ret30"] > 0, "month up", "month down")
    out["by month sign u5"] = d.groupby("sign").apply(summ)
    out["by coin u5"] = d.groupby("coin").apply(summ)
    out["by year u5"] = d.groupby("year").apply(summ)
    d["vq"] = pd.qcut(d["vrel"], 3, labels=["light", "mid", "heavy"])
    out["by volume tercile u5"] = d.groupby("vq").apply(summ)
    out["corr z vs u5 (spearman)"] = pd.Series(stats.spearmanr(d["z"], d["u5"], nan_policy="omit")[:2], index=["rho", "p"])
    return out
