def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, hi, lo, op = b["close"], b["high"], b["low"], b["open"]
            f = {}
            ll = lo.rolling(30).min()
            f["days_since_low30"] = lo.rolling(30).apply(lambda x: 29 - np.argmin(x), raw=True)
            f["bounce_from_low30"] = c / ll - 1
            f["depth_from_high30"] = c / hi.rolling(30).max() - 1
            f["ret1"] = c.pct_change()
            f["ret3"] = c.pct_change(3)
            f["ret10"] = c.pct_change(10)
            f["ret20"] = c.pct_change(20)
            r1 = c.pct_change()
            f["vol10_over_vol60"] = r1.rolling(10).std() / r1.rolling(60).std()
            rng = (hi - lo)
            f["range_over_atr20"] = rng / rng.rolling(20).mean()
            f["close_pos_in_day"] = (c - lo) / rng.replace(0, np.nan)
            f["down_days_10"] = (r1 < 0).rolling(10).sum()
            f["vol_ratio_5_30"] = b["volume"].rolling(5).mean() / b["volume"].rolling(30).mean()
            f["dist_ma20"] = c / c.rolling(20).mean() - 1
            fwd = c.shift(-H) / c - 1
            idx = np.arange(0, len(b), H)
            g = pd.DataFrame({k: v.iloc[idx].values for k, v in f.items()})
            g["fwd"] = fwd.iloc[idx].values
            g["fa"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).iloc[idx].values
            g["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].astype(str).values
            g["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.iloc[idx].values
            g["coin"] = coin; g["win"] = w
            rows.append(g)
    G = pd.concat(rows, ignore_index=True)
    G = G[G["fwd"].notna()]
    G["ex"] = G["fwd"] - G.groupby("coin")["fwd"].transform("mean")
    F = G[G["fa"]].copy()
    feats = [k for k in F.columns if k not in ("fwd","fa","day","wd","coin","win","ex")]
    out = []
    for k in feats:
        d = F[[k, "ex", "day", "win"]].dropna()
        if len(d) < 30: continue
        x = (d[k] - d[k].mean()) / d[k].std()
        y = d["ex"]
        beta = (x * y).sum() / (x * x).sum()
        res = y - y.mean() - beta * x
        s = pd.DataFrame({"s": x * res, "day": d["day"]}).groupby("day")["s"].sum()
        Gn = len(s)
        se = np.sqrt((s ** 2).sum() * Gn / (Gn - 1)) / (x * x).sum()
        q = pd.qcut(d[k].rank(method="first"), 3, labels=False)
        top, bot = y[q == 2], y[q == 0]
        # half split consistency by window order
        wn = d["win"].str[1:].astype(int)
        h1 = d[wn <= 12]; h2 = d[wn > 12]
        c1 = stats.spearmanr(h1[k], h1["ex"])[0] if len(h1) > 10 else np.nan
        c2 = stats.spearmanr(h2[k], h2["ex"])[0] if len(h2) > 10 else np.nan
        out.append({"feat": k, "n": len(d), "days": Gn, "beta_per_sd_%": beta*100, "clust_t": beta/se,
                    "top3_%": top.mean()*100, "bot3_%": bot.mean()*100,
                    "welch_t_top_bot": stats.ttest_ind(top, bot, equal_var=False)[0],
                    "rho_w1_12": c1, "rho_w13_18": c2})
    res = pd.DataFrame(out).set_index("feat").round(3)
    # baseline
    base = pd.Series({"fa_cases": len(F), "fa_mean_fwd_%": F["fwd"].mean()*100, "fa_mean_ex_%": F["ex"].mean()*100,
                      "all_mean_fwd_%": G["fwd"].mean()*100, "fa_t_ex": stats.ttest_1samp(F["ex"], 0)[0]})
    bycoin = F.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    bywd = F.groupby("wd")["ex"].agg(["count", "mean"]).round(4)
    # book: days around best/worst book days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    D = pd.concat(dd)
    D = D[D["book_return"].notna()]
    act = D[D["book_return"].abs() > 1e-9]
    q = act["book_return"].quantile([0.05, 0.95])
    ext = pd.Series({"active_coin_days": len(act), "book_mean_bps": act["book_return"].mean()*1e4,
                     "worst5%_mean_bps": act[act.book_return <= q.iloc[0]].book_return.mean()*1e4,
                     "best5%_mean_bps": act[act.book_return >= q.iloc[1]].book_return.mean()*1e4,
                     "share_gain_from_best5%": act[act.book_return >= q.iloc[1]].book_return.sum()/act.book_return.sum()})
    return {"baseline": base.round(3), "features_in_falling_agitated": res, "by_coin": bycoin,
            "by_weekday": bywd, "book_extremes": ext.round(3)}
