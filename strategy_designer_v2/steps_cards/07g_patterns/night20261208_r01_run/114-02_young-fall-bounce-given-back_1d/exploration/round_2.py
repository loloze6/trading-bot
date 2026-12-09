def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    def build(H):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values; n = len(b)
                tr = b["regime_trend"].values; ag = b["regime_agitation"].values
                s = pd.Series(c)
                r5 = s.pct_change(5).values
                lr = np.log(s).diff()
                vol = lr.rolling(30).std().values
                r10 = s.pct_change(10).values
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, n - H, H):
                    rows.append(dict(coin=coin, w=w, fwd=c[i+H]/c[i]-1, trend=tr[i], agit=ag[i],
                                     r5=r5[i], r10=r10[i], vol=vol[i], year=ts[i].year, day=ts[i].normalize()))
        d = pd.DataFrame(rows)
        d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
        d["z5"] = d["r5"] / (d["vol"] * np.sqrt(5))
        d["az5"] = d["z5"].abs()
        return d
    def summ(g):
        x = g["ex"].dropna()
        dd = g.assign(e=g["ex"]).groupby("day")["e"].sum()
        tday = x.mean() / (np.sqrt(((g.assign(dev=g["ex"]-x.mean()).groupby("day")["dev"].sum())**2).sum()) / len(x)) if len(x) > 2 else np.nan
        return pd.Series({"n": len(g), "mean_ex%": 100*x.mean(), "t_day": tday, "up%": 100*(g["fwd"] > 0).mean()})
    for H in [5, 10]:
        d = build(H)
        f = d[d.trend == "falling"].dropna(subset=["z5"]).copy()
        f["az5q"] = pd.qcut(f["az5"], 4, labels=False, duplicates="drop")
        out[f"H{H}_falling_by_abs_z5"] = f.groupby("az5q").apply(summ)
        out[f"H{H}_falling_abs_z5_spearman"] = stats.spearmanr(f["az5"], f["ex"])[0]
        f["lowmove"] = f["az5q"] == 0
        out[f"H{H}_falling_lowmove_by_year"] = f[f.lowmove].groupby("year").apply(summ)
        out[f"H{H}_falling_lowmove_by_agit"] = f[f.lowmove].groupby("agit").apply(summ)
        a = d.dropna(subset=["z5"]).copy()
        a["az5q"] = a.groupby("trend")["az5"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
        out[f"H{H}_all_trend_by_abs_z5"] = a.groupby(["trend", "az5q"]).apply(summ)
        a["z5q"] = a.groupby("trend")["z5"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
        out[f"H{H}_falling_agit_by_z5"] = a[(a.trend=="falling")].groupby(["agit","z5q"]).apply(summ)
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin))
    T = pd.concat(T)
    out["trades"] = T.groupby("side")["net_profit_loss_percent"].agg(["count","mean","median"])
    T["efq"] = pd.qcut(T["entry_forecast"].abs(), 4, labels=False, duplicates="drop")
    out["trades_by_entry_strength"] = T.groupby("efq")["net_profit_loss_percent"].agg(["count","mean",lambda x: stats.ttest_1samp(x,0)[0]])
    # book days by agitation
    D = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.normalize()
            reg = b.groupby("day")[["regime_trend","regime_agitation"]].last()
            x = dd.copy(); x["day"] = pd.to_datetime(x["day"]).dt.normalize()
            x = x.merge(reg, left_on="day", right_index=True, how="left")
            x["prev_agit"] = x["regime_agitation"].shift(1); x["prev_trend"] = x["regime_trend"].shift(1)
            D.append(x.assign(coin=coin))
    D = pd.concat(D)
    Df = D[D.prev_trend == "falling"]
    out["book_falling_by_agit_bps"] = Df.groupby("prev_agit")[["book_return","coin_return"]].agg(lambda x: 1e4*x.mean())
    return out
