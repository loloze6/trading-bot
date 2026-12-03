def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [5, 10, 20, 40]
    drift = {}
    for coin, wins in bars.items():
        for h in hs:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            v = df["volume"].astype(float)
            m1 = v.rolling(30).mean()
            m0 = v.shift(30).rolling(30).mean()
            lvr = np.log(m1 / m0).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            inreg = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")).values
            fc = df["forecast"].values
            for h in hs:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not inreg[i] or pd.isna(fc[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=yr[i], fc=fc[i], lvr=lvr[i],
                                     ex=r - drift[(coin, h)], r=r))
    d = pd.DataFrame(rows)
    out = {}
    def reg(g, x="fc"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 5 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr))
    out["slope_fc_by_h"] = d.groupby("h").apply(reg)
    out["slope_lvr_by_h"] = d.groupby("h").apply(lambda g: reg(g, "lvr"))
    d20 = d[d.h == 20]
    out["h20_by_coin"] = d20.groupby("coin").apply(reg)
    out["h20_by_year"] = d20.groupby("year").apply(reg)
    def side(g):
        res = {}
        for nm, sub in [("short_fc<0", g[g.fc < 0]), ("long_fc>0", g[g.fc > 0])]:
            e = sub["ex"]
            res[nm + "_n"] = len(e)
            res[nm + "_mean_ex"] = e.mean()
            res[nm + "_t"] = e.mean() / (e.std() / np.sqrt(len(e))) if len(e) > 2 else np.nan
            res[nm + "_mean_raw"] = sub["r"].mean()
        return pd.Series(res)
    out["side_by_h"] = d.groupby("h").apply(side)
    q = d20.dropna(subset=["lvr"]).copy()
    q["qlvr"] = pd.qcut(q["lvr"], 5, labels=False)
    out["h20_lvr_quintile"] = q.groupby("qlvr").agg(n=("ex", "size"), lvr=("lvr", "mean"),
                                                   mean_ex=("ex", "mean"), mean_raw=("r", "mean"))
    q2 = d20.copy()
    q2["qfc"] = pd.qcut(q2["fc"].rank(method="first"), 5, labels=False)
    out["h20_fc_quintile"] = q2.groupby("qfc").agg(n=("ex", "size"), fc=("fc", "mean"),
                                                  mean_ex=("ex", "mean"))
    out["corr_fc_lvr_h20"] = float(d20[["fc", "lvr"]].corr().iloc[0, 1])
    return out
