def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # --- book on regime days
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["d"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("d").tail(1).set_index("d")
            dd = days[c][w].copy(); dd["d"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("d")
            dd["inreg"] = ((last["regime_trend"] == "rising") & (last["regime_agitation"] == "agitated")).reindex(dd.index)
            dd["pos_prev"] = last["postRebalance_current_allocation"].reindex(dd.index).shift(1)
            dd["inreg_prev"] = dd["inreg"].shift(1)
            dd["coin"] = c; dd["w"] = w
            dd["year"] = dd.index.year
            rows.append(dd.reset_index())
    D = pd.concat(rows)
    cm = D.groupby("coin")["coin_return"].mean()
    D["mkt"] = D["pos_prev"] * D["coin"].map(cm)
    R = D[D["inreg_prev"] == True].dropna(subset=["book_return"])
    out["book_by_coin"] = R.groupby("coin").agg(n=("book_return", "size"), mean_bps=("book_return", lambda x: x.mean()*1e4),
        sum=("book_return", "sum"), mkt_bps=("mkt", lambda x: x.mean()*1e4), hold_bps=("coin_return", lambda x: x.mean()*1e4),
        avgpos=("pos_prev", "mean"))
    out["book_by_window"] = R.groupby("w").agg(n=("book_return", "size"), sum=("book_return", "sum"), hold_sum=("coin_return", "sum"))
    out["book_by_year"] = R.groupby("year").agg(n=("book_return", "size"), sum=("book_return", "sum"), hold_sum=("coin_return", "sum"))
    bd = R.groupby("d")[["book_return", "mkt", "coin_return"]].mean()
    out["book_total"] = pd.Series({"days": len(bd), "mean_bps": bd.book_return.mean()*1e4,
        "mkt_bps": bd.mkt.mean()*1e4, "timing_bps": (bd.book_return - bd.mkt).mean()*1e4,
        "t_book": stats.ttest_1samp(bd.book_return, 0).statistic,
        "hold_bps": bd.coin_return.mean()*1e4,
        "top10days_share": bd.book_return.nlargest(10).sum()/bd.book_return.sum()})
    # trades
    T = pd.concat([t.assign(coin=c) for c in data["trades"] for t in data["trades"][c].values() if len(t)])
    tn = T["net_profit_loss_percent"]
    out["trades"] = pd.Series({"n": len(T), "mean": tn.mean(), "sum": tn.sum(), "top5_share": tn.nlargest(5).sum()/tn.sum(),
        "win": (tn > 0).mean(), "median_days": T["duration_minutes"].median()/1440})
    # --- signal analysis on regime bars, several horizons
    cases = []
    for h in [1, 3, 5, 10, 20]:
        for c in bars:
            allr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                allr += [cl[i+h]/cl[i]-1 for i in range(0, len(cl)-h, h)]
            drift = np.mean(allr) if allr else np.nan
            for w, b in bars[c].items():
                b = b.reset_index(drop=True)
                cl = b["close"]; r = cl.pct_change()
                sd = r.rolling(20).std()
                width = ((b["high"]-b["low"])/cl)/sd
                up20 = cl/cl.shift(20)-1
                reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
                for i in range(0, len(b)-h, h):
                    if reg[i] and not np.isnan(width[i]):
                        cases.append(dict(h=h, coin=c, w=w, width=width[i], up=r[i] > 0, up20=up20[i] > 0,
                            ex=cl[i+h]/cl[i]-1-drift, tot=cl[i+h]/cl[i]-1, clpos=(cl[i]-b["low"][i])/(b["high"][i]-b["low"][i]+1e-12)))
    C = pd.DataFrame(cases)
    C["terc"] = C.groupby("h")["width"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]))
    res = []
    for h, g in C.groupby("h"):
        top = g[g.terc == 3].ex; bot = g[g.terc == 1].ex
        rho = stats.spearmanr(g.width, g.ex)
        res.append(dict(h=h, n=len(g), all_ex=g.ex.mean(), all_tot=g.tot.mean(), top=top.mean(), mid=g[g.terc == 2].ex.mean(), bot=bot.mean(),
            t_tb=stats.ttest_ind(top, bot, equal_var=False).statistic, rho=rho.correlation,
            t_all=stats.ttest_1samp(g.ex, 0).statistic,
            up20_ex=g[g.up20].ex.mean(), dn20_ex=g[~g.up20].ex.mean(), n_dn20=(~g.up20).sum()))
    out["signal_by_h"] = pd.DataFrame(res)
    g = C[C.h == 5]
    out["h5_by_up_terc"] = g.groupby(["up", "terc"]).ex.agg(["size", "mean"])
    g["cpt"] = pd.cut(g.clpos, [-.01, .33, .67, 1.01], labels=["low", "mid", "high"])
    out["h5_by_closepos"] = g.groupby("cpt").ex.agg(["size", "mean", lambda x: stats.ttest_1samp(x, 0).statistic])
    out["h5_by_coin"] = g.groupby("coin").ex.agg(["size", "mean"])
    return out
