def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            size = vol * c / tc.replace(0, np.nan)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std().shift(1)
            cnt_ratio = np.log(tc / tc.rolling(30, min_periods=20).mean().shift(1))
            size_ratio = np.log(size / size.rolling(30, min_periods=20).mean().shift(1))
            vol_ratio = np.log(vol / vol.rolling(30, min_periods=20).mean().shift(1))
            for h in (2, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z": r1 / sd, "cnt": cnt_ratio, "size": size_ratio, "vr": vol_ratio,
                "f2": b["f2"], "f5": b["f5"],
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in (2, 5):
        m = d[d.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        d[f"u{h}"] = d[f"f{h}"] - d["coin"].map(m)
    g2 = d[(d.pos % 2 == 0)].dropna(subset=["u2", "z", "cnt", "size"])
    out = {}
    def summ(x, col="u2"):
        x = x[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    g2 = g2.copy()
    g2["regime"] = g2.trend.astype(str) + " " + g2.agit.astype(str)
    g2["zq"] = pd.qcut(g2.z, 5, labels=False)
    g2["cq"] = pd.qcut(g2.cnt, 5, labels=False)
    g2["sq"] = pd.qcut(g2["size"], 5, labels=False)
    out["by day-move quintile (2d unusual)"] = g2.groupby("zq").apply(summ)
    out["by count quintile"] = g2.groupby("cq").apply(summ)
    out["by size quintile"] = g2.groupby("sq").apply(summ)
    out["zq x cq mean%"] = g2.pivot_table(index="zq", columns="cq", values="u2", aggfunc="mean") * 100
    out["zq x sq mean%"] = g2.pivot_table(index="zq", columns="sq", values="u2", aggfunc="mean") * 100
    out["by regime"] = g2.groupby("regime").apply(summ)
    falls = g2[g2.z < 0]
    out["falls: regime x (cnt>0 & size<0)"] = falls.groupby(["agit", (falls.cnt > 0) & (falls["size"] < 0)]).apply(summ)
    out["by weekday"] = g2.groupby("wd").apply(summ)
    out["by year"] = g2.groupby("year").apply(summ)
    g5 = d[(d.pos % 5 == 0)].dropna(subset=["u5", "z", "cnt", "size"]).copy()
    g5["zq"] = pd.qcut(g5.z, 5, labels=False)
    g5["sq"] = pd.qcut(g5["size"], 5, labels=False)
    out["5d: zq x sq mean%"] = g5.pivot_table(index="zq", columns="sq", values="u5", aggfunc="mean") * 100
    out["5d by sq"] = g5.groupby("sq").apply(lambda x: summ(x, "u5"))
    # correlations
    out["spearman u2 vs features"] = pd.Series({k: stats.spearmanr(g2[k], g2.u2)[0] for k in ["z", "cnt", "size", "vr"]})
    out["signed size*z vs u2"] = pd.Series({"rho": stats.spearmanr(np.sign(g2.z) * g2["size"], np.sign(g2.z) * g2.u2)[0]})
    return out
