def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    gridrows = []
    FC = "debug_info.components.up_vol_share.post_pipeline_value"
    for coin, ws in bars.items():
        allr = []
        for w, b in ws.items():
            allr.append((b["close"].pct_change().shift(-1)).dropna())
        cmean = pd.concat(allr).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            nxt = c.shift(-1) / c - 1
            up = (c.diff() > 0).astype(float)
            raw = (b["volume"] * up).rolling(20).sum() / b["volume"].rolling(20).sum()
            ret20 = c / c.shift(20) - 1
            vol20 = c.pct_change().rolling(20).std()
            upfrac = up.rolling(20).mean()
            inr = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            pos = b["postRebalance_current_allocation"]
            fc = b[FC] if FC in b.columns else pd.Series(np.nan, index=b.index)
            df = pd.DataFrame({"coin": coin, "w": w, "inr": inr, "pos": pos, "nxt": nxt,
                               "cmean": cmean, "raw": raw, "fc": fc,
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(df)
            for h in [1, 3, 5, 10, 20]:
                idx = np.arange(0, len(b) - h, h)
                fr = c.shift(-h) / c - 1
                g = pd.DataFrame({"coin": coin, "w": w, "h": h, "inr": inr.iloc[idx].values,
                                  "fr": fr.iloc[idx].values, "raw": raw.iloc[idx].values,
                                  "fc": fc.iloc[idx].values, "pos": pos.iloc[idx].values,
                                  "ret20": ret20.iloc[idx].values, "vol20": vol20.iloc[idx].values,
                                  "upfrac": upfrac.iloc[idx].values})
                gridrows.append(g)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.inr & D.nxt.notna()].copy()
    R["g"] = R.pos * R.nxt
    R["mkt"] = R.pos * R.cmean
    out["book_coinday_mean_bps"] = pd.Series({"gain": R.g.mean()*1e4, "market_part": R.mkt.mean()*1e4,
                                               "timing": (R.g - R.mkt).mean()*1e4, "mean_pos": R.pos.mean(),
                                               "hold_mean": R.nxt.mean()*1e4,
                                               "share_in_pos": (R.pos.abs() > 1e-6).mean(), "n": len(R)}).round(3)
    out["by_coin"] = R.groupby("coin").agg(n=("g", "size"), gain_sum=("g", "sum"), mkt_sum=("mkt", "sum"),
                                          hold_sum=("nxt", "sum"), pos=("pos", "mean")).round(3)
    out["by_window"] = R.groupby("w").agg(n=("g", "size"), gain_sum=("g", "sum"), hold_sum=("nxt", "sum")).round(3)
    out["by_year"] = R.groupby("year").agg(n=("g", "size"), gain_sum=("g", "sum"), hold_sum=("nxt", "sum")).round(3)
    s = R.g.sort_values(ascending=False)
    out["top_concentration"] = pd.Series({"total": s.sum(), "top10": s.head(10).sum(), "top30": s.head(30).sum(),
                                          "bottom10": s.tail(10).sum(), "n": len(s)}).round(3)
    # position vs raw share: daily gain by raw-share tercile
    Rq = R.dropna(subset=["raw"]).copy()
    Rq["q"] = pd.qcut(Rq.raw.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["daily_by_raw_tercile"] = Rq.groupby("q").agg(n=("g", "size"), pos=("pos", "mean"),
                                                      nxt_bps=("nxt", lambda x: x.mean()*1e4),
                                                      g_sum=("g", "sum")).round(3)
    G = pd.concat(gridrows, ignore_index=True)
    G = G[G.inr & G.fr.notna()].copy()
    res = []
    regs = []
    for h, gg in G.groupby("h"):
        gg = gg.copy()
        gg["ex"] = gg.fr - gg.groupby("coin").fr.transform("mean")
        for var in ["raw", "fc", "pos", "ret20", "vol20", "upfrac"]:
            x = gg.dropna(subset=[var])
            if len(x) < 30: continue
            q = pd.qcut(x[var].rank(method="first"), 3, labels=False)
            top = x.ex[q == 2]; bot = x.ex[q == 0]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            rho = stats.spearmanr(x[var], x.ex).correlation
            res.append({"h": h, "var": var, "n": len(x), "mean_fr": x.fr.mean(), "bot_ex": bot.mean(),
                        "mid_ex": x.ex[q == 1].mean(), "top_ex": top.mean(), "t_top_bot": t, "rho": rho})
        # raw share vs ret20 jointly (OLS, standardised)
        x = gg.dropna(subset=["raw", "ret20", "vol20"])
        if len(x) > 30:
            X = np.column_stack([np.ones(len(x)),
                                 (x.raw - x.raw.mean())/x.raw.std(),
                                 (x.ret20 - x.ret20.mean())/x.ret20.std(),
                                 (x.vol20 - x.vol20.mean())/x.vol20.std()])
            y = x.ex.values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            e = y - X @ beta
            s2 = e @ e / (len(y) - 4)
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            regs.append({"h": h, "n": len(x), "b_raw": beta[1], "t_raw": beta[1]/se[1],
                         "b_ret20": beta[2], "t_ret20": beta[2]/se[2], "b_vol20": beta[3], "t_vol20": beta[3]/se[3],
                         "corr_raw_ret20": np.corrcoef(x.raw, x.ret20)[0, 1]})
    out["grid_terciles"] = pd.DataFrame(res).round(4)
    out["joint_regression"] = pd.DataFrame(regs).round(4)
    # h=10 by coin and by year-ish window: raw tercile spread
    g10 = G[G.h == 10].copy()
    g10["ex"] = g10.fr - g10.groupby("coin").fr.transform("mean")
    g10 = g10.dropna(subset=["raw"])
    g10["q"] = pd.qcut(g10.raw.rank(method="first"), 3, labels=False)
    out["h10_by_coin"] = g10.groupby("coin").apply(lambda x: pd.Series({
        "n": len(x), "ex_top": x.ex[x.q == 2].mean(), "ex_bot": x.ex[x.q == 0].mean(),
        "rho": stats.spearmanr(x.raw, x.ex).correlation if len(x) > 5 else np.nan})).round(4)
    return out
