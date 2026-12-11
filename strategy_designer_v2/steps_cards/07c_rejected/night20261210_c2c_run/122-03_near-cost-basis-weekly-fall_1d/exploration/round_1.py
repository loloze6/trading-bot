def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 7, 14]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs) if rs else np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            vw = (c * v).rolling(60, min_periods=60).sum() / v.rolling(60, min_periods=60).sum()
            gap = (c / vw - 1)
            r10 = c / c.shift(10) - 1
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"]
            for h in H:
                for i in range(0, len(b) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    ret = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, ret=ret, unus=ret - drift[(coin, h)][0],
                                     strength=(ret - drift[(coin, h)][0]) / drift[(coin, h)][1],
                                     gap=gap.iloc[i], r10=r10.iloc[i], fc=fc.iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ret=g.ret.mean(), mean_unus=g.unus.mean(),
                              t_unus=g.unus.mean() / (g.unus.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan,
                              share_up=(g.ret > 0).mean()))
    out["by_h_all_regime"] = df.groupby("h").apply(summ)
    d = df.dropna(subset=["gap"]).copy()
    d["gapq"] = pd.cut(d.gap, [-1, -0.3, -0.2, -0.12, -0.06, 0, 5], labels=["<-30", "-30..-20", "-20..-12", "-12..-6", "-6..0", "above"])
    out["by_h_gap"] = d.groupby(["h", "gapq"]).apply(summ)
    d7 = d[d.h == 7]
    out["corr_gap_unus_by_h"] = d.groupby("h").apply(lambda g: pd.Series(dict(n=len(g), rho=stats.spearmanr(g.gap, g.unus)[0], p=stats.spearmanr(g.gap, g.unus)[1])))
    e = df.dropna(subset=["r10"]).copy()
    e["r10q"] = pd.qcut(e.r10, 4, labels=["q1_low", "q2", "q3", "q4_high"])
    out["by_h_r10"] = e.groupby(["h", "r10q"]).apply(summ)
    out["h7_by_coin"] = df[df.h == 7].groupby("coin").apply(summ)
    out["h7_by_year"] = df[df.h == 7].groupby("year").apply(summ)
    out["h7_by_window"] = df[df.h == 7].groupby("w").apply(summ)
    return out
