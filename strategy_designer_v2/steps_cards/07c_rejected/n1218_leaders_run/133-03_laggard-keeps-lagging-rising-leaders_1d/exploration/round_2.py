def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats

    def build(H):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                oc = [c for c in b.columns if c.startswith("other_close_")]
                closes = pd.concat([b["close"].rename("self")] + [b[c] for c in oc], axis=1).astype(float)
                n = len(b)
                lr5 = np.log(closes / closes.shift(5))
                fr = closes.shift(-H) / closes - 1
                mkt = fr.mean(axis=1, skipna=True)
                rel = fr["self"] - mkt
                others = lr5.drop(columns="self")
                for i in range(0, n, H):
                    o = others.iloc[i].dropna()
                    if len(o) < 3 or pd.isna(lr5["self"].iat[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, wn=int(w[1:]), ts=b["timestamp"].iat[i],
                                     coin5=lr5["self"].iat[i], top3=o.nlargest(3).mean(),
                                     bot3=o.nsmallest(3).mean(), mkt5=lr5.iloc[i].mean(),
                                     trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                     raw=fr["self"].iat[i], rel=rel.iat[i]))
        d = pd.DataFrame(rows).dropna(subset=["rel"])
        d["rel"] = d["rel"] - d.groupby("coin")["rel"].transform("mean")
        d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
        return d

    def ct(x, val="rel"):
        x = x.dropna(subset=[val])
        if len(x) < 5:
            return pd.Series({"mean%": np.nan, "t_day": np.nan, "n": len(x), "days": 0})
        dev = x[val] - x[val].mean()
        s = dev.groupby(x["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(x)
        return pd.Series({"mean%": 100 * x[val].mean(), "t_day": x[val].mean() / se, "n": len(x),
                          "days": x["day"].nunique()})

    res = {}
    summary = []
    for H in (1, 5, 10, 20):
        d = build(H)
        dn = d[(d.bot3 < 0) & (d.coin5 - d.bot3 >= 0.10)].copy()
        up = d[(d.top3 > 0) & (d.top3 - d.coin5 >= 0.10)].copy()
        for name, g, gap in (("falling leaders", dn, dn.coin5 - dn.bot3), ("rising leaders", up, up.top3 - up.coin5)):
            s = ct(g)
            lr = stats.linregress(gap, g["rel"])
            s["slope_on_gap"] = lr.slope
            s["slope_t"] = lr.slope / lr.stderr
            s["raw_mean%"] = 100 * g["raw"].mean()
            summary.append(s.rename(f"{name} H{H}"))
        # all grid: slope of rel on coin-minus-market
        a = d.copy(); a["spread"] = a.coin5 - a.mkt5
        lr = stats.linregress(a["spread"], a["rel"])
        summary.append(pd.Series({"slope_on_gap": lr.slope, "slope_t": lr.slope / lr.stderr, "n": len(a)}).rename(f"all grid spread H{H}"))
        if H == 20:
            dn["q"] = pd.qcut(dn.coin5 - dn.bot3, 4, labels=["q1", "q2", "q3", "q4"])
            res["falling leaders H20, by gap quartile"] = dn.groupby("q").apply(ct).round(3)
            dn["half"] = np.where(dn.wn <= 9, "w1-w9", "w10-w18")
            res["falling leaders H20, by window half"] = dn.groupby("half").apply(ct).round(3)
            res["falling leaders H20, by trend"] = dn.groupby("trend").apply(ct).round(3)
            res["falling leaders H20, by agit"] = dn.groupby("agit").apply(ct).round(3)
            res["falling leaders H20, by coin"] = dn.groupby("coin").apply(ct).round(3)
            dn["cside"] = np.where(dn.coin5 > 0, "coin up", "coin down/flat")
            res["falling leaders H20, by coin own sign"] = dn.groupby("cside").apply(ct).round(3)
        if H == 10:
            dn["q"] = pd.qcut(dn.coin5 - dn.bot3, 4, labels=["q1", "q2", "q3", "q4"])
            res["falling leaders H10, by gap quartile"] = dn.groupby("q").apply(ct).round(3)
        if H == 1:
            a["q"] = pd.qcut(a["spread"], 5, labels=["s1", "s2", "s3", "s4", "s5"])
            res["all grid H1 rel by coin-minus-market quintile"] = a.groupby("q").apply(ct).round(3)
    res["summary by horizon (non-overlapping grids)"] = pd.DataFrame(summary).round(4)
    return res
