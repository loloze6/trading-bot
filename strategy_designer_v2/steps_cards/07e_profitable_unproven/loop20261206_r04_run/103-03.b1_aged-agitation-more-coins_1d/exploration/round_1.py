def explore(data):
    import pandas as pd, numpy as np, json
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    out = {}

    def get_age(v):
        try:
            if isinstance(v, str):
                v = json.loads(v.replace("'", '"').replace("None","null").replace("nan","null"))
            if isinstance(v, dict):
                a = v.get("agitation_age", {})
                if isinstance(a, dict):
                    return a.get("last_history_value", np.nan)
        except Exception:
            return np.nan
        return np.nan

    # book on regime days: per day, the position held at that close times the next day's coin return
    rows = []
    cases = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["year"] = b["ts"].dt.year
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["bv"] = b["postRebalance_total_value"]
            b["bret"] = b["total_portfolio_value"].shift(-1) / b["postRebalance_total_value"] - 1
            if "debug_info.components" in b:
                b["age"] = b["debug_info.components"].map(get_age)
            else:
                b["age"] = np.nan
            # run length of agitation label inside window (lower bound)
            g = (b["regime_agitation"] != b["regime_agitation"].shift()).cumsum()
            b["agrun"] = b.groupby(g).cumcount() + 1
            gf = (b["regime_trend"] != b["regime_trend"].shift()).cumsum()
            b["fallrun"] = b.groupby(gf).cumcount() + 1
            hi60 = b["close"].rolling(60, min_periods=20).max()
            b["depth"] = b["close"] / hi60 - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            lo20 = b["close"].rolling(20, min_periods=5).min()
            b["off_low"] = b["close"] / lo20 - 1
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["w"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["inreg"] & B["r1"].notna()]
    # drift: mean daily return of the coin over all windows
    drift = B.groupby("coin")["r1"].mean()
    R = R.assign(gain=R["pos"] * R["r1"], mkt=R["pos"] * R["coin"].map(drift))
    out["regime coin-days by coin"] = R.groupby("coin").agg(n=("gain","size"), mean_pos=("pos","mean"),
        gain_bps=("gain", lambda x: x.mean()*1e4), sum_gain=("gain","sum"), mkt_bps=("mkt", lambda x: x.mean()*1e4),
        coin_ret_bps=("r1", lambda x: x.mean()*1e4))
    out["regime by window"] = R.groupby("w").agg(n=("gain","size"), sum_gain=("gain","sum"),
        coin_ret_bps=("r1", lambda x: x.mean()*1e4)).sort_values("sum_gain")
    out["regime by year"] = R.groupby("year").agg(n=("gain","size"), sum_gain=("gain","sum"),
        coin_ret_bps=("r1", lambda x: x.mean()*1e4))
    out["total gain vs market part (bps/day)"] = pd.Series({"gain": R["gain"].mean()*1e4, "mkt": R["mkt"].mean()*1e4,
        "timing": (R["gain"]-R["mkt"]).mean()*1e4, "n": len(R)})
    # concentration: top days
    s = R["gain"].sort_values(ascending=False)
    out["share of total gain from top 10 / 20 coin-days"] = pd.Series({"total": s.sum(), "top10": s.head(10).sum(), "top20": s.head(20).sum()})

    # forward returns by age (non-overlapping grid per horizon), excess over drift
    res = []
    for h in (1, 3, 5, 10, 20):
        dh = B.groupby("coin").apply(lambda d: d[d.index.isin(d.groupby("w").cumcount()[lambda x: x % h == 0].index)][f"f{h}"].mean())
        G = B[(B.groupby(["coin","w"]).cumcount() % h == 0) & B["inreg"] & B[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(dh)
        for var in ("age", "agrun", "fallrun", "depth", "ret20", "off_low"):
            x = G[[var, "ex"]].dropna()
            if len(x) > 10 and x[var].std() > 0:
                r = stats.linregress(x[var], x["ex"])
                rho = stats.spearmanr(x[var], x["ex"]).correlation
                res.append({"h": h, "var": var, "n": len(x), "slope_t": r.slope / r.stderr, "spearman": rho,
                            "mean_ex%": x["ex"].mean()*100, "t_mean": x["ex"].mean()/(x["ex"].std()/np.sqrt(len(x)))})
    out["fwd excess vs vars in regime"] = pd.DataFrame(res).round(3)

    # 5-day by age terciles
    G = B[(B.groupby(["coin","w"]).cumcount() % 5 == 0) & B["inreg"] & B["f5"].notna()].copy()
    for var in ("age", "agrun", "depth", "ret20"):
        x = G[[var, "f5"]].dropna()
        if len(x) > 20:
            x["q"] = pd.qcut(x[var].rank(method="first"), 3, labels=["low","mid","high"])
            out[f"f5 by {var} tercile"] = x.groupby("q").agg(n=("f5","size"), mean_pct=("f5", lambda v: v.mean()*100),
                med_pct=("f5", lambda v: v.median()*100), lo=(var,"min"), hi=(var,"max"))
    out["age column non-null in regime"] = int(R["age"].notna().sum())
    return out
