def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean h-return over all windows, non-overlapping grid
        drift = {}
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            ret7 = c / c.shift(7) - 1
            scaled = ret7 / (sd * np.sqrt(7))
            r1abs = r1 / sd
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in (1, 3, 5, 10):
                for i in range(0, len(c) - h, h):
                    if not fa.iloc[i] or np.isnan(scaled.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, year=yr.iloc[i], h=h, s=scaled.iloc[i],
                                     ret7=ret7.iloc[i], d1=r1abs.iloc[i],
                                     fwd=c.iloc[i + h] / c.iloc[i] - 1,
                                     ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[h],
                                     fc=b["forecast"].iloc[i], day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        t = m / (g["ex"].std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_ex": m, "t": t, "mean_tot": g["fwd"].mean(), "corr_s": g[["s", "ex"]].corr().iloc[0, 1] if n > 3 else np.nan})
    df["sq"] = pd.qcut(df["s"], 5, labels=False, duplicates="drop") if len(df) else 0
    out["by_h_quintile_scaled7"] = df.groupby(["h", "sq"]).apply(summ)
    out["by_h_all"] = df.groupby("h").apply(summ)
    d3 = df[df.h == 3]
    out["h3_down_by_coin"] = d3[d3.s < 0].groupby("coin").apply(summ)
    out["h3_down_by_year"] = d3[d3.s < 0].groupby("year").apply(summ)
    out["h3_up_vs_down"] = d3.groupby(d3.s < 0).apply(summ)
    d1q = pd.qcut(d3["d1"], 4, labels=False, duplicates="drop")
    out["h3_by_lastday_quartile"] = d3.groupby(d1q).apply(summ)
    for h in (3, 5, 10):
        dd = df[(df.h == h) & (df.s < 0)]
        if len(dd) > 5:
            r = stats.spearmanr(-dd["s"], dd["ex"])
            out[f"spearman_fallsize_ex_h{h}"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(dd)}"
    return out
