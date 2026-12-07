def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"]); b["year"] = b["ts"].dt.year
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            g = (b["regime_agitation"] != b["regime_agitation"].shift()).cumsum()
            b["agrun"] = b.groupby(g).cumcount() + 1
            gf = (b["regime_trend"] != b["regime_trend"].shift()).cumsum()
            b["fallrun"] = b.groupby(gf).cumcount() + 1
            gr = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["regrun"] = b.groupby(gr).cumcount() + 1
            b["first_trend_bar"] = (b.groupby(gf).ngroup() == 0)  # run starts at window start: censored
            hi60 = b["close"].rolling(60, min_periods=20).max()
            b["depth"] = b["close"] / hi60 - 1
            for h in (1, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["grid5"] = (np.arange(len(b)) % 5 == 0)
            b["coin"] = coin; b["w"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    dc = B[B["grid5"] & B["f5"].notna()].groupby("coin")["f5"].mean()
    G = B[B["grid5"] & B["inreg"] & B["f5"].notna()].copy()
    G["ex"] = G["f5"] - G["coin"].map(dc)
    out["debug comp sample type"] = str(type(B["debug_info.components"].dropna().iloc[0])) if B["debug_info.components"].notna().any() else "none"
    out["debug comp sample"] = str(B.loc[B["inreg"], "debug_info.components"].dropna().head(1).tolist())[:300]
    res = []
    for name, sub in [("all", G), ("no w17", G[G["w"] != "w17"]), ("w17", G[G["w"] == "w17"]),
                      ("BTC", G[G["coin"] == "BTCUSD"]), ("LTC", G[G["coin"] == "LTCUSD"]),
                      ("uncensored runs", G[~G["first_trend_bar"]])]:
        for var in ("fallrun", "regrun", "agrun", "depth"):
            x = sub[[var, "ex"]].dropna()
            if len(x) > 8 and x[var].std() > 0:
                r = stats.linregress(x[var], x["ex"])
                res.append({"set": name, "var": var, "n": len(x), "slope_t": r.slope / r.stderr,
                            "spearman": stats.spearmanr(x[var], x["ex"]).correlation})
    out["5d excess slope by subset"] = pd.DataFrame(res).round(3)
    # joint regression fallrun + depth
    x = G[["fallrun", "depth", "agrun", "ex"]].dropna()
    X = np.column_stack([np.ones(len(x)), (x["fallrun"]-x["fallrun"].mean())/x["fallrun"].std(),
                         (x["depth"]-x["depth"].mean())/x["depth"].std(), (x["agrun"]-x["agrun"].mean())/x["agrun"].std()])
    beta, *_ = np.linalg.lstsq(X, x["ex"].values, rcond=None)
    resid = x["ex"].values - X @ beta
    s2 = resid @ resid / (len(x) - 4)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["joint 5d: fallrun, depth, agrun (std)"] = pd.DataFrame({"beta%": beta*100, "t": beta/se}, index=["const","fallrun","depth","agrun"]).round(3)
    # fallrun terciles, 5d
    G["q"] = pd.qcut(G["fallrun"].rank(method="first"), 3, labels=["young","mid","old"])
    out["f5 by fallrun tercile"] = G.groupby("q").agg(n=("f5","size"), mean_pct=("f5", lambda v: v.mean()*100),
        med_pct=("f5", lambda v: v.median()*100), hit=("f5", lambda v: (v>0).mean()), lo=("fallrun","min"), hi=("fallrun","max"))
    out["f5 by fallrun tercile, no w17"] = G[G["w"]!="w17"].groupby("q").agg(n=("f5","size"), mean_pct=("f5", lambda v: v.mean()*100))
    # book daily gain on regime days by fallrun tercile
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["gain"] = R["pos"] * R["r1"]
    R["q"] = pd.qcut(R["fallrun"].rank(method="first"), 3, labels=["young","mid","old"])
    out["book gain by fallrun tercile (daily)"] = R.groupby("q").agg(n=("gain","size"), gain_bps=("gain", lambda v: v.mean()*1e4),
        sum_gain=("gain","sum"), coin_bps=("r1", lambda v: v.mean()*1e4), lo=("fallrun","min"), hi=("fallrun","max"))
    # w17 by coin
    out["w17 by coin"] = R[R["w"]=="w17"].groupby("coin").agg(n=("gain","size"), sum_gain=("gain","sum"), coin_bps=("r1", lambda v: v.mean()*1e4))
    # largest days share
    s = R["gain"].sort_values(ascending=False)
    out["gain without top 10 coin-days"] = pd.Series({"total": s.sum(), "minus top10": s.iloc[10:].sum(), "n": len(s)})
    return out
