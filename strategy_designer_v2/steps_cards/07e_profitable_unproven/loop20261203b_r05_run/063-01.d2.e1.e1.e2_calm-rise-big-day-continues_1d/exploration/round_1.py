def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # daily book in regime
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["ret1"]
            b["dret"] = b["close"].pct_change()
            sd = b["dret"].rolling(30).std()
            b["z"] = b["dret"] / sd
            b["fwd10"] = b["close"].shift(-10) / b["close"] - 1
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            b["fwd1"] = b["ret1"]
            b["coin"] = coin; b["win"] = w; b["year"] = b["ts"].dt.year
            b["pos_i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows)
    drift1 = B.groupby("coin")["ret1"].mean()
    B["drift1"] = B["coin"].map(drift1)
    R = B[B["inreg"] & B["ret1"].notna()]
    out["regime coin-days by coin"] = R.groupby("coin").agg(n=("gain","size"), meangain_bps=("gain", lambda x: x.mean()*1e4), sumgain=("gain","sum"), meanpos=("pos","mean"), coinret_bps=("ret1", lambda x: x.mean()*1e4))
    R = R.assign(mkt=R["pos"]*R["drift1"], timing=R["gain"]-R["pos"]*R["drift1"])
    out["decomp all (bps/coin-day)"] = pd.Series({"gain": R.gain.mean()*1e4, "market": R.mkt.mean()*1e4, "timing": R.timing.mean()*1e4, "t_timing": stats.ttest_1samp(R.timing,0).statistic, "t_gain": stats.ttest_1samp(R.gain,0).statistic, "coin_ret_in_regime": R.ret1.mean()*1e4, "coin_drift_all": B.ret1.mean()*1e4})
    out["by window"] = R.groupby("win").agg(n=("gain","size"), gain_bps=("gain", lambda x: x.mean()*1e4), timing_bps=("timing", lambda x: x.mean()*1e4), coin_bps=("ret1", lambda x: x.mean()*1e4))
    out["by year"] = R.groupby("year").agg(n=("gain","size"), gain_bps=("gain", lambda x: x.mean()*1e4), timing_bps=("timing", lambda x: x.mean()*1e4), coin_bps=("ret1", lambda x: x.mean()*1e4))
    # top days concentration
    g = R.sort_values("gain", ascending=False)["gain"]
    out["share of total gain from top 10/20 coin-days"] = pd.Series({"total": g.sum(), "top10": g.head(10).sum(), "top20": g.head(20).sum(), "n": len(g)})
    # all-regime days z buckets, fwd returns minus drift (overlapping ok as descriptive; give also grid)
    RR = B[B["inreg"] & B["fwd10"].notna() & B["z"].notna()].copy()
    drift10 = B[B["pos_i"] % 10 == 0].groupby("coin")["fwd10"].mean()
    RR["ex10"] = RR["fwd10"] - RR["coin"].map(drift10)
    RR["zb"] = pd.cut(RR["z"], [-np.inf, -1.5, -0.5, 0, 0.5, 1.5, np.inf])
    grid = RR[RR["pos_i"] % 10 == 0]
    out["grid: ex10 by z bucket"] = grid.groupby("zb", observed=True)["ex10"].agg(["count","mean","std"])
    out["all bars: ex10/fwd3/fwd1 by z bucket"] = RR.groupby("zb", observed=True).agg(n=("ex10","size"), ex10=("ex10","mean"), fwd3=("fwd3","mean"), fwd1=("fwd1","mean"))
    # 60-day trailing return as situation
    B["r60"] = B.groupby(["coin","win"])["close"].transform(lambda c: c/c.shift(60)-1)
    RR2 = B[B["inreg"] & B["fwd10"].notna() & B["r60"].notna() & (B["pos_i"]%10==0)].copy()
    RR2["ex10"] = RR2["fwd10"] - RR2["coin"].map(drift10)
    RR2["q"] = pd.qcut(RR2["r60"], 4)
    out["grid: ex10 by 60d return quartile"] = RR2.groupby("q", observed=True)["ex10"].agg(["count","mean"])
    out["corr r60 ex10 grid"] = stats.pearsonr(RR2.r60, RR2.ex10)[0]
    return out
