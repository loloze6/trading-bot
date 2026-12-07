def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            allr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            b["r1n"] = c.shift(-1) / c - 1
            for hz in (1, 3, 5, 10):
                b[f"f{hz}"] = c.shift(-hz) / c - 1
            b["ret3"] = c / c.shift(3) - 1
            b["ret10"] = c / c.shift(10) - 1
            rng3 = h.rolling(3).max() - l.rolling(3).min()
            b["ratio"] = rng3 / (h - l).rolling(20).mean()
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w; b["mu"] = mu
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["idx"] = np.arange(len(b))
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    r = d[d["inreg"] & d["r1n"].notna()].copy()
    r["gain"] = r["pos"] * r["r1n"]
    r["mkt"] = r["pos"] * r["mu"]
    out = {}
    out["by_coin"] = r.groupby("coin").agg(days=("gain", "size"), mean_gain_bps=("gain", lambda x: x.mean()*1e4), sum_gain=("gain", "sum"), mkt_sum=("mkt", "sum"), mean_pos=("pos", "mean"))
    out["by_year"] = r.groupby("year").agg(days=("gain", "size"), sum_gain=("gain", "sum"), mkt_sum=("mkt", "sum"), hold_sum=("r1n", "sum"))
    out["by_win"] = r.groupby("win").agg(days=("gain", "size"), sum_gain=("gain", "sum"), hold_sum=("r1n", "sum"))
    out["total_gain_vs_mkt"] = pd.Series({"sum_gain": r["gain"].sum(), "mkt_part": r["mkt"].sum(),
                                          "pos_on_ret3pos_mean": r.loc[r.ret3 > 0, "pos"].mean(),
                                          "pos_on_ret3neg_mean": r.loc[r.ret3 <= 0, "pos"].mean(),
                                          "gain_held_into_ret3neg_days": r.loc[r.ret3 <= 0, "gain"].sum()})
    g = r["gain"].sort_values(ascending=False)
    out["top_days_share"] = pd.Series({"top10_sum": g.head(10).sum(), "top30_sum": g.head(30).sum(), "all": g.sum()})
    # grid analysis
    grid = d[d["inreg"] & (d["idx"] % 5 == 0)].copy()
    res = []
    for hz in (1, 3, 5, 10):
        gg = grid.dropna(subset=[f"f{hz}", "ret3"])
        ex = gg[f"f{hz}"] - gg["mu"] * hz
        up = ex[gg.ret3 > 0]; dn = ex[gg.ret3 <= 0]
        t = stats.ttest_ind(up, dn, equal_var=False).statistic
        res.append({"hz": hz, "n_up": len(up), "ex_up_%": up.mean()*100, "n_dn": len(dn), "ex_dn_%": dn.mean()*100, "t_up_minus_dn": t,
                    "corr_ratio_upside": np.corrcoef(gg.loc[gg.ret3 > 0, "ratio"].fillna(gg.ratio.median()), up)[0, 1],
                    "corr_ret3": np.corrcoef(gg["ret3"], ex)[0, 1], "corr_ret10": np.corrcoef(gg["ret10"].fillna(0), ex)[0, 1]})
    out["horizons_sign"] = pd.DataFrame(res)
    gg = grid.dropna(subset=["f5", "ret3", "ratio"]).copy()
    gg["ex5"] = gg["f5"] - gg["mu"] * 5
    up = gg[gg.ret3 > 0].copy()
    up["q_ratio"] = pd.qcut(up["ratio"], 4, labels=False)
    out["up_by_ratio_q"] = up.groupby("q_ratio").agg(n=("ex5", "size"), ratio=("ratio", "mean"), ex5=("ex5", "mean"))
    gg["q_ret3"] = pd.qcut(gg["ret3"], 5, labels=False)
    out["all_by_ret3_q"] = gg.groupby("q_ret3").agg(n=("ex5", "size"), ret3=("ret3", "mean"), ex5=("ex5", "mean"), ratio=("ratio", "mean"))
    gg["q_ret10"] = pd.qcut(gg["ret10"], 5, labels=False)
    out["all_by_ret10_q"] = gg.groupby("q_ret10").agg(n=("ex5", "size"), ret10=("ret10", "mean"), ex5=("ex5", "mean"))
    return out
