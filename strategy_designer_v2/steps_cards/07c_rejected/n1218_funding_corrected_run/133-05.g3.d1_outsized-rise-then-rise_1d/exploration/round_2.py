def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    H = [1, 2]
    for coin, wins in data["bars"].items():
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
                for i in np.arange(0, len(b) - h, h):
                    if np.isnan(z.iloc[i]) or np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=b["timestamp"].iloc[i], z=z.iloc[i],
                                     un=fwd.iloc[i] - drift[h], st=(fwd.iloc[i] - drift[h]) / sd[h],
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    def tclu(g, col="un"):
        n = len(g); m = g[col].mean()
        dev = g.assign(d=g[col] - m).groupby("day")["d"].sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series(dict(n=n, days=len(dev), mean=m, t=m / se if se > 0 else np.nan))
    def slope(g):
        if len(g) < 30: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        zc = g["z"].clip(-4, 4)
        s = stats.linregress(zc, g["st"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr))
    out = {}
    d1 = df[df["h"] == 1].copy()
    # signed reversal: unusual move in the direction opposite to the day's move
    d1["rev"] = -np.sign(d1["z"]) * d1["un"]
    big = d1[d1["z"].abs() > 1].copy()
    big["side"] = np.where(big["z"] > 0, "after_up", "after_down")
    out["rev_h1_absz_gt1_by_side"] = big.groupby("side").apply(lambda g: tclu(g, "rev")).round(4)
    out["rev_h1_absz_gt1_all"] = tclu(big, "rev").round(4).to_frame().T
    out["slope_h1_clipped_by_trend"] = d1.groupby("trend").apply(slope).round(4)
    out["slope_h1_clipped_by_ag"] = d1.groupby("ag").apply(slope).round(4)
    out["slope_h1_clipped_by_coin"] = d1.groupby("coin").apply(slope).round(4)
    out["slope_h1_clipped_by_year"] = d1.groupby("yr").apply(slope).round(4)
    out["rev_h1_big_by_trend_ag"] = big.groupby(["trend", "ag"]).apply(lambda g: tclu(g, "rev")).round(4)
    d2 = df[df["h"] == 2]
    out["slope_h2_clipped"] = slope(d2).round(4).to_frame().T
    out["slope_h1_clipped_all"] = slope(d1).round(4).to_frame().T
    return out
