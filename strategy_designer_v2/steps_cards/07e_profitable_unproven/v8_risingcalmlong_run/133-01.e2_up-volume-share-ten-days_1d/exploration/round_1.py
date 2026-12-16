def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    gridrows = []
    for coin, ws in bars.items():
        # coin mean daily return over all windows
        allr = []
        for w, b in ws.items():
            r = b["close"].pct_change().shift(-1)
            allr.append(r.dropna())
        cmean = pd.concat(allr).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            nxt = c.shift(-1) / c - 1
            up = (c.diff() > 0).astype(float)
            raw = (b["volume"] * up).rolling(20).sum() / b["volume"].rolling(20).sum()
            inr = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            pos = b["postRebalance_current_allocation"]
            fc = b["debug_info.components.up_vol_share.post_pipeline_value"]
            df = pd.DataFrame({"coin": coin, "w": w, "inr": inr, "pos": pos, "nxt": nxt,
                               "cmean": cmean, "raw": raw, "fc": fc,
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(df)
            for h in [1, 3, 5, 10, 20]:
                idx = np.arange(0, len(b) - h, h)
                fr = c.shift(-h) / c - 1
                g = pd.DataFrame({"coin": coin, "w": w, "h": h, "inr": inr.iloc[idx].values,
                                  "fr": fr.iloc[idx].values, "raw": raw.iloc[idx].values,
                                  "fc": fc.iloc[idx].values, "pos": pos.iloc[idx].values})
                gridrows.append(g)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.inr & D.nxt.notna()].copy()
    R["g"] = R.pos * R.nxt
    R["mkt"] = R.pos * R.cmean
    out["book_coinday_mean_bps"] = pd.Series({"gain": R.g.mean()*1e4, "market_part": R.mkt.mean()*1e4,
                                               "timing": (R.g - R.mkt).mean()*1e4, "mean_pos": R.pos.mean(),
                                               "share_in_pos": (R.pos.abs() > 1e-6).mean(), "n": len(R)})
    out["by_coin"] = R.groupby("coin").agg(n=("g", "size"), gain_sum=("g", "sum"), mkt_sum=("mkt", "sum"),
                                          hold_sum=("nxt", "sum"), pos=("pos", "mean")).round(3)
    out["by_window"] = R.groupby("w").agg(n=("g", "size"), gain_sum=("g", "sum"), hold_sum=("nxt", "sum")).round(3)
    out["by_year"] = R.groupby("year").agg(n=("g", "size"), gain_sum=("g", "sum"), hold_sum=("nxt", "sum")).round(3)
    # top trades days concentration
    s = R.g.sort_values(ascending=False)
    out["top_concentration"] = pd.Series({"total": s.sum(), "top10": s.head(10).sum(), "top30": s.head(30).sum(),
                                          "bottom10": s.tail(10).sum()})
    G = pd.concat(gridrows, ignore_index=True)
    G = G[G.inr & G.fr.notna()].copy()
    res = []
    for h, gg in G.groupby("h"):
        gg = gg.copy()
        gg["ex"] = gg.fr - gg.groupby("coin").fr.transform("mean")
        for var in ["raw", "fc", "pos"]:
            x = gg.dropna(subset=[var])
            if len(x) < 30: continue
            q = pd.qcut(x[var].rank(method="first"), 3, labels=False)
            top = x.ex[q == 2]; bot = x.ex[q == 0]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            rho = stats.spearmanr(x[var], x.ex).correlation
            res.append({"h": h, "var": var, "n": len(x), "mean_fr": x.fr.mean(), "bot_ex": bot.mean(),
                        "mid_ex": x.ex[q == 1].mean(), "top_ex": top.mean(), "t_top_bot": t, "rho": rho})
    out["grid_terciles"] = pd.DataFrame(res).round(4)
    return out
