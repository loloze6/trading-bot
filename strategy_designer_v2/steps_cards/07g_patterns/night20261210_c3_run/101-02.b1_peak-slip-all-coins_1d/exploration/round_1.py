def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = [5, 10, 20]
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            vol10 = r1.rolling(10, min_periods=8).std()
            hi20 = c.rolling(20, min_periods=15).max()
            lo20 = c.rolling(20, min_periods=15).min()
            feat = pd.DataFrame({
                "slip": (c / hi20 - 1) / vol30,
                "rise_from_low": (c / lo20 - 1) / vol30,
                "r1": r1 / vol30,
                "r5": (c / c.shift(5) - 1) / (vol30 * np.sqrt(5)),
                "r20": (c / c.shift(20) - 1) / (vol30 * np.sqrt(20)),
                "volratio": vol10 / vol30,
                "range": ((b["high"] - b["low"]) / c) / vol30,
                "closepos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "volu": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
            })
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(0, len(c) - h, h):
                    if not rc.iloc[i]:
                        continue
                    d = feat.iloc[i].to_dict()
                    d.update(h=h, coin=coin, win=w, day=ts.iloc[i].normalize(),
                             wd=ts.iloc[i].dayofweek, yr=ts.iloc[i].year,
                             ex=c.iloc[i + h] / c.iloc[i] - 1 - coin_mean[(coin, h)])
                    rows.append(d)
    df = pd.DataFrame(rows)
    out["cases_by_h"] = df.groupby("h").size()

    def ct(sub):
        g = sub.groupby("day")["ex"].sum()
        n = len(sub); nd = len(g)
        if nd < 3: return np.nan
        return sub["ex"].mean() / (g.std(ddof=1) * np.sqrt(nd) / n)

    res = []
    for h in H:
        s = df[df.h == h]
        for f in ["slip", "rise_from_low", "r1", "r5", "r20", "volratio", "range", "closepos", "volu"]:
            ss = s.dropna(subset=[f])
            q = pd.qcut(ss[f], 3, labels=["lo", "mid", "hi"], duplicates="drop")
            r = {"h": h, "f": f}
            for lab in ["lo", "mid", "hi"]:
                sub = ss[q == lab]
                r[lab + "_m%"] = round(100 * sub["ex"].mean(), 2)
                r[lab + "_t"] = round(ct(sub), 2)
            rho, p = stats.spearmanr(ss[f], ss["ex"])
            r["rho"] = round(rho, 3); r["n"] = len(ss)
            res.append(r)
    out["terciles"] = pd.DataFrame(res)
    s = df[df.h == 10]
    out["h10_by_weekday"] = s.groupby("wd")["ex"].agg(["mean", "count"])
    out["h10_by_year"] = s.groupby("yr")["ex"].agg(["mean", "count"])
    out["h10_by_coin"] = s.groupby("coin")["ex"].agg(["mean", "count"])
    # book: days by regime, worst/best days context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            x = d.copy()
            x["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values[:len(x)] if len(b) == len(x) else np.nan
            x["alloc"] = b["postRebalance_current_allocation"].shift(1).values[:len(x)] if len(b) == len(x) else np.nan
            x["coin"] = coin
            dd.append(x)
    dd = pd.concat(dd)
    dd = dd[dd["rc"] == True]
    out["book_rc_coinday_mean_bps"] = round(1e4 * dd["book_return"].mean(), 2)
    out["coin_rc_coinday_mean_bps"] = round(1e4 * dd["coin_return"].mean(), 2)
    out["alloc_mean_on_rc"] = round(dd["alloc"].mean(), 3)
    return out
