def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    hs = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        # coin mean h-return over all windows, grid
        drift = {}
        for h in hs:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            hi = b["high"].rolling(10).max().values
            lo = b["low"].rolling(10).min().values
            pos = (c - lo) / (hi - lo)
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ret5p = pd.Series(c).pct_change(5).values
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            n = len(c)
            for h in hs:
                for i in range(0, n - h, h):
                    if not reg.iloc[i] or np.isnan(pos[i]) or np.isnan(ret1[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, pos=pos[i], down=ret1[i] < 0,
                                     ret1=ret1[i], ret5=ret5p[i], ex=r - drift[h], tot=r,
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    out = {}
    def slope(d):
        if len(d) < 10:
            return pd.Series(dict(n=len(d)))
        g = 0.5 - d["pos"]
        s = stats.linregress(g, d["ex"])
        return pd.Series(dict(n=len(d), slope=s.slope, t=s.slope / s.stderr, mean_ex=d["ex"].mean(),
                              t_mean=d["ex"].mean() / (d["ex"].std() / np.sqrt(len(d)))))
    # by horizon, down days, lower half and all positions
    res = []
    for h in hs:
        for dn in [True, False]:
            d = df[(df.h == h) & (df.down == dn)]
            s1 = slope(d); s1["h"] = h; s1["down"] = dn; s1["subset"] = "all pos"
            s2 = slope(d[d.pos < 0.5]); s2["h"] = h; s2["down"] = dn; s2["subset"] = "lower half"
            res += [s1, s2]
    out["slope_by_h_side"] = pd.DataFrame(res)
    d3 = df[(df.h == 3) & df.down]
    d3 = d3.assign(q=pd.cut(d3.pos, [0, 0.1, 0.25, 0.5, 0.75, 1.0001], include_lowest=True))
    out["h3_down_by_pos_bucket"] = d3.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"), med_ex=("ex", "median"), tot=("tot", "mean"))
    d10 = df[(df.h == 10) & df.down]
    d10 = d10.assign(q=pd.cut(d10.pos, [0, 0.1, 0.25, 0.5, 0.75, 1.0001], include_lowest=True))
    out["h10_down_by_pos_bucket"] = d10.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"), tot=("tot", "mean"))
    out["h3_down_by_coin"] = d3.groupby("coin").apply(slope)
    out["h3_down_by_year"] = d3.groupby("yr").apply(slope)
    # size of the down day: deeper falls
    dd = d3[d3.pos < 0.5].copy()
    dd["fq"] = pd.qcut(dd.ret1, 3, labels=["big fall", "mid", "small fall"])
    out["h3_lowhalf_by_fallsize"] = dd.groupby("fq").agg(n=("ex", "size"), mean_ex=("ex", "mean"), r1=("ret1", "mean"))
    dd["f5"] = pd.qcut(dd.ret5, 3, labels=["5d big fall", "mid", "5d up/small"])
    out["h3_lowhalf_by_5dret"] = dd.groupby("f5").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    return out
