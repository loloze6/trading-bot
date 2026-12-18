def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            closes = pd.concat([b["close"].rename("self")] + [b[c] for c in oc], axis=1).astype(float)
            n = len(b)
            lr5 = np.log(closes / closes.shift(5))
            for H in (1, 5, 10, 20):
                pass
            fw = {}
            for H in (1, 3, 5, 10, 20):
                fr = closes.shift(-H) / closes - 1
                mkt = fr.mean(axis=1, skipna=True)
                fw[H] = (fr["self"], fr["self"] - mkt)
            others = lr5.drop(columns="self")
            top3 = others.apply(lambda r: r.dropna().nlargest(3).mean() if r.notna().sum() >= 3 else np.nan, axis=1)
            bot3 = others.apply(lambda r: r.dropna().nsmallest(3).mean() if r.notna().sum() >= 3 else np.nan, axis=1)
            mktpast = lr5.mean(axis=1)
            for i in range(0, n, 5):
                r = dict(coin=coin, w=w, pos=i, day=i,
                         coin5=lr5["self"].iat[i], top3=top3.iat[i], bot3=bot3.iat[i],
                         mkt5=mktpast.iat[i], trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                         fc=b["forecast"].iat[i], ts=b["timestamp"].iat[i])
                for H in fw:
                    r[f"raw{H}"] = fw[H][0].iat[i]; r[f"rel{H}"] = fw[H][1].iat[i]
                rows.append(r)
    d = pd.DataFrame(rows).dropna(subset=["coin5", "top3", "bot3"])
    d["gap_up"] = d["top3"] - d["coin5"]
    d["gap_dn"] = d["coin5"] - d["bot3"]
    # relative fwd minus coin mean relative
    for H in (1, 3, 5, 10, 20):
        d[f"rel{H}"] = d[f"rel{H}"] - d.groupby("coin")[f"rel{H}"].transform("mean")
    def summ(g, cols):
        out = {}
        for c in cols:
            x = g[c].dropna()
            out[c + "_mean%"] = 100 * x.mean()
            out[c + "_t"] = x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan
        out["n"] = len(g)
        return pd.Series(out)
    res = {}
    up = d[(d.top3 > 0) & (d.gap_up >= 0.10)].copy()
    up["q"] = pd.qcut(up["gap_up"], 4, labels=["q1", "q2", "q3", "q4"])
    res["rising leaders, by gap quartile"] = up.groupby("q").apply(summ, ["rel1", "rel5", "rel10", "rel20"]).round(3)
    res["rising leaders, raw fwd by gap q"] = up.groupby("q").apply(summ, ["raw5", "raw10"]).round(3)
    dn = d[(d.bot3 < 0) & (d.gap_dn >= 0.10)].copy()
    dn["q"] = pd.qcut(dn["gap_dn"], 4, labels=["q1", "q2", "q3", "q4"])
    res["falling leaders, by gap quartile"] = dn.groupby("q").apply(summ, ["rel1", "rel5", "rel10", "rel20"]).round(3)
    res["falling leaders, raw fwd by gap q"] = dn.groupby("q").apply(summ, ["raw5", "raw10"]).round(3)
    res["rising leaders by trend"] = up.groupby("trend").apply(summ, ["rel5", "rel10"]).round(3)
    res["rising leaders by agit"] = up.groupby("agit").apply(summ, ["rel5", "rel10"]).round(3)
    res["falling leaders by trend"] = dn.groupby("trend").apply(summ, ["rel5", "rel10"]).round(3)
    res["rising leaders by coin"] = up.groupby("coin").apply(summ, ["rel5"]).round(3)
    # all-grid slope of rel5 on gap (signed: top3 - coin when market up)
    allc = d.copy()
    allc["spread"] = allc["coin5"] - allc["mkt5"]
    sl = {}
    for H in (1, 5, 10, 20):
        x = allc[["spread", f"rel{H}"]].dropna()
        lr = stats.linregress(x["spread"], x[f"rel{H}"])
        sl[f"H{H}"] = pd.Series({"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(x)})
    res["all grid: fwd rel on coin-minus-market 5d"] = pd.DataFrame(sl).T.round(4)
    # coin's own past move within rising-leader gaps: coin fell vs flat
    up["coinside"] = np.where(up.coin5 < 0, "coin down", "coin up/flat")
    res["rising leaders by coin own sign"] = up.groupby("coinside").apply(summ, ["rel5", "raw5"]).round(3)
    return res
