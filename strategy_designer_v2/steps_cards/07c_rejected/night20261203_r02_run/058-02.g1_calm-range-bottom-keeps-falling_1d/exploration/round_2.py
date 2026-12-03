def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            poss = {}
            for L in (10, 20, 40):
                hi = b["high"].rolling(L, min_periods=L).max()
                lo = b["low"].rolling(L, min_periods=L).min()
                poss[L] = ((b["close"] - lo) / (hi - lo) * 2 - 1).values
            for h in (3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, p10=poss[10][i], p20=poss[20][i], p40=poss[40][i],
                                     ret=c[i + h] / c[i] - 1, fc=b["forecast"].iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=str(b["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    cc = d[(d.tr == "choppy") & (d.ag == "calm")].copy()
    out = {}
    def sl(g, x, y="ex"):
        g = g.dropna(subset=[x, y])
        if len(g) < 6 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        s = stats.linregress(g[x], g[y])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr))
    r = []
    for h in (3, 5, 10):
        for L in ("p10", "p20", "p40"):
            g = cc[cc.h == h]
            s = sl(g, L); s["h"] = h; s["range"] = L
            s2 = sl(g, L, "ret"); s["t_total"] = s2["t"]
            r.append(s)
    out["cc slope on range position, by range length and horizon"] = pd.DataFrame(r).round(4)
    c5 = cc[cc.h == 5]
    out["cc h5 p20 slope, bottom half only"] = sl(c5[c5.p20 <= 0], "p20").round(4)
    out["cc h5 p20 slope, top half only"] = sl(c5[c5.p20 > 0], "p20").round(4)
    out["cc h5 ex: bottom half minus top half"] = pd.Series(dict(
        bot_mean=c5[c5.p20 <= 0]["ex"].mean(), top_mean=c5[c5.p20 > 0]["ex"].mean(),
        n_bot=(c5.p20 <= 0).sum(), n_top=(c5.p20 > 0).sum(),
        welch_t=stats.ttest_ind(c5[c5.p20 <= 0]["ex"], c5[c5.p20 > 0]["ex"], equal_var=False, nan_policy="omit").statistic)).round(4)
    out["cc h5 slope by coin"] = c5.groupby("coin").apply(lambda g: sl(g, "p20")).round(4)
    out["cc h5 slope by year"] = c5.groupby("yr").apply(lambda g: sl(g, "p20")).round(4)
    # leave one coin out
    out["cc h5 slope leave one coin out"] = pd.DataFrame({c: sl(c5[c5.coin != c], "p20") for c in c5.coin.unique()}).T.round(4)
    # day-clustered: average per day then regress
    dd = c5.dropna(subset=["p20"]).groupby("day")[["p20", "ex"]].mean()
    out["cc h5 slope on day means"] = sl(dd, "p20").round(4)
    out["cc h5 slope on recorded forecast (bars in regime)"] = sl(c5[c5.fc < 0], "fc").round(4)
    out["cc h5 short side: share of bot-half cases falling"] = pd.Series(dict(
        share_ret_neg=(c5[c5.p20 <= 0]["ret"] < 0).mean(), mean_ret=c5[c5.p20 <= 0]["ret"].mean())).round(4)
    return out
