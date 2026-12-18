def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        # per coin normal drift per horizon, non-overlapping
        drift = {}; sd = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rr); sd[h] = np.std(rr, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            z = r / r.rolling(20).std()
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    if np.isnan(z.iloc[i]) or np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=b["timestamp"].iloc[i],
                                     z=z.iloc[i], ret=fwd.iloc[i], un=fwd.iloc[i] - drift[h],
                                     st=(fwd.iloc[i] - drift[h]) / sd[h],
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["zb"] = pd.cut(df["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])

    def tclu(g):
        s = g.groupby("day")["un"].sum()
        n = len(g)
        m = g["un"].mean()
        se = np.sqrt((s - 0).pow(2).sum() - 0) / n if len(s) > 1 else np.nan
        # cluster-robust se for mean
        dev = g.assign(d=g["un"] - m).groupby("day")["d"].sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series(dict(n=n, days=len(dev), mean_un=m, mean_tot=g["ret"].mean(),
                              strength=g["st"].mean(), t=m / se if se > 0 else np.nan))
    out = {}
    out["by_zbin_h"] = df.groupby(["h", "zb"]).apply(tclu).round(4)
    big = df[df["h"] == 5]
    big_up = big[big["z"] > 1]
    big_dn = big[big["z"] < -1]
    out["up_h5_by_trend_ag"] = big_up.groupby(["trend", "ag"]).apply(tclu).round(4)
    out["dn_h5_by_trend_ag"] = big_dn.groupby(["trend", "ag"]).apply(tclu).round(4)
    out["up_h5_by_coin"] = big_up.groupby("coin").apply(tclu).round(4)
    out["up_h5_by_year"] = big_up.groupby("yr").apply(tclu).round(4)
    out["dn_h5_by_year"] = big_dn.groupby("yr").apply(tclu).round(4)
    # graded slope
    res = {}
    for h in H:
        g = df[df["h"] == h]
        s = stats.linregress(g["z"], g["st"])
        res[h] = dict(slope=s.slope, t=s.slope / s.stderr, n=len(g))
    out["slope_strength_on_z"] = pd.DataFrame(res).T.round(4)
    return out
