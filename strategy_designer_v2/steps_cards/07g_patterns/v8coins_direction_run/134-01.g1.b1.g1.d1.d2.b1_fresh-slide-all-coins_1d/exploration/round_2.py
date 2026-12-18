def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    for H in [5, 10]:
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                r1 = c.pct_change()
                vol = r1.rolling(20).std()
                z1 = r1 / vol
                slide = (c / c.shift(2) - 1) / vol
                sharp2 = z1.shift(2)
                r5 = (c / c.shift(5) - 1) / (vol * np.sqrt(5))
                r20 = (c / c.shift(20) - 1) / (vol * np.sqrt(20))
                rng = (b["high"] - b["low"]).astype(float) / c / vol
                pos = ((c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)).astype(float)
                vrel = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
                fwd = c.shift(-H) / c - 1
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, len(b), H):
                    rows.append(dict(coin=coin, w=w, ts=ts.iloc[i], trend=b.loc[i, "regime_trend"], agit=b.loc[i, "regime_agitation"],
                                     z1=z1.iloc[i], slide=slide.iloc[i], sharp2=sharp2.iloc[i], r5=r5.iloc[i], r20=r20.iloc[i],
                                     rng=rng.iloc[i], pos=pos.iloc[i], vrel=vrel.iloc[i], fwd=fwd.iloc[i], wd=ts.iloc[i].weekday()))
        df = pd.DataFrame(rows).dropna(subset=["fwd"])
        df["ex"] = df["fwd"] - df["coin"].map(df.groupby("coin")["fwd"].mean())
        df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
        def summ(g):
            x = g["ex"].dropna()
            return pd.Series({"n": len(x), "mean_ex": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
        out[f"H{H} by regime"] = df.groupby("reg").apply(summ)
        res = []
        for reg, g in df.groupby("reg"):
            for col in ["z1", "slide", "r5", "r20", "rng", "pos", "vrel"]:
                gg = g[[col, "ex"]].dropna()
                if len(gg) > 30:
                    rho, p = stats.spearmanr(gg[col], gg["ex"])
                    if p < 0.05:
                        res.append(dict(reg=reg, var=col, n=len(gg), rho=rho, p=p))
        out[f"H{H} significant spearman (p<0.05)"] = pd.DataFrame(res) if res else "none"
        # all regimes pooled
        res2 = []
        for col in ["z1", "slide", "r5", "r20", "rng", "pos", "vrel"]:
            gg = df[[col, "ex"]].dropna()
            rho, p = stats.spearmanr(gg[col], gg["ex"])
            res2.append(dict(var=col, n=len(gg), rho=rho, p=p))
        out[f"H{H} pooled spearman"] = pd.DataFrame(res2).set_index("var")
        # sharp fall then slide vs rebound, calm regimes
        cal = df[df["agit"] == "calm"].copy()
        cal["grp"] = np.where(cal["sharp2"] <= -2, np.where(cal["slide"] < 0, "sharp+slide", "sharp+rebound"),
                              np.where(cal["slide"] < -1, "slide no sharp", "other"))
        out[f"H{H} calm groups"] = cal.groupby("grp").apply(summ)
        out[f"H{H} by weekday"] = df.groupby("wd").apply(summ)
    return out
