def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o, hi, lo, c = df["open"], df["high"], df["low"], df["close"]
            rng = (hi - lo).replace(0, np.nan)
            loc = (c - lo) / rng
            body = (c - o) / rng
            ush = (hi - np.maximum(o, c)) / rng
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=15).std().shift(1)
            z = r1 / sd
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                idx = np.arange(0, len(df) - h, h)
                for i in idx:
                    if not rc.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, loc=loc.iloc[i], body=body.iloc[i], ush=ush.iloc[i],
                                     z=z.iloc[i], fr=fr, un=fr - drift[(coin, h)], yr=yr.iloc[i],
                                     day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows).dropna(subset=["z", "loc"])
    def tcl(g):
        s = g.groupby("day")["un"].sum(); D = len(s); n = len(g)
        m = g["un"].mean()
        if D < 3: return np.nan
        se = np.sqrt((s - s.mean() * 0 - g.groupby("day").size() * m).pow(2).sum() * D / (D - 1)) / n
        return m / se
    def summ(g):
        return pd.Series(dict(n=len(g), mean_un_pct=100*g["un"].mean(), t_day=tcl(g),
                              mean_total_pct=100*g["fr"].mean()))
    out = {}
    up = d[d["z"] > 0]
    up = up.assign(zb=pd.cut(up["z"], [0, 0.5, 1.0, 1.5, 2.5, 99]),
                   locb=pd.cut(up["loc"], [-0.01, 0.6, 0.8, 0.95, 1.01]),
                   ushb=pd.cut(up["ush"], [-0.01, 0.05, 0.15, 0.3, 1.01]))
    for h in [2, 3]:
        u = up[up.h == h]
        out[f"h{h} up days by z"] = u.groupby("zb", observed=True).apply(summ)
        out[f"h{h} up days by loc"] = u.groupby("locb", observed=True).apply(summ)
        out[f"h{h} up days by upper shadow"] = u.groupby("ushb", observed=True).apply(summ)
        rho, p = stats.spearmanr(u["z"] * u["loc"], u["un"])
        out[f"h{h} up days spearman z*loc vs un"] = f"{rho:.3f} p{p:.3f} n{len(u)}"
    core = up[(up.h == 2) & (up["z"] > 0.5) & (up["loc"] >= 0.6) & (up["loc"] < 0.95)]
    out["h2 core (z>0.5, loc 0.6-0.95)"] = summ(core)
    out["h2 core by coin"] = core.groupby("coin").apply(summ)
    out["h2 core by year"] = core.groupby("yr").apply(summ)
    out["h2 core by window"] = core.groupby("w").apply(summ)
    allz = d[(d.h == 2) & (d["z"] > 0.5)]
    out["h2 z>0.5 by year"] = allz.groupby("yr").apply(summ)
    out["h2 z>0.5 by coin"] = allz.groupby("coin").apply(summ)
    return out
