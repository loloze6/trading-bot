def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allg = []
        tmp = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            b["rr"] = rng / rng.rolling(20, min_periods=10).mean()
            b["rr_prev"] = rng / rng.shift(1).rolling(20, min_periods=10).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r1"] = b["close"].pct_change()
            b["r5p"] = b["close"] / b["close"].shift(5) - 1
            b["r20p"] = b["close"] / b["close"].shift(20) - 1
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["z1"] = b["r1"] / b["vol20"].shift(1)
            b["vr"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["fwd"] = b["close"].shift(-H) / b["close"] - 1
            b["fwd1"] = b["close"].shift(-1) / b["close"] - 1
            g = b.iloc[::H].copy()
            g["win"] = w
            g["coin"] = coin
            g["wd"] = pd.to_datetime(g["timestamp"]).dt.weekday
            g["yr"] = pd.to_datetime(g["timestamp"]).dt.year
            g["alloc"] = g["postRebalance_current_allocation"]
            allg.append(g)
        cg = pd.concat(allg)
        drift = cg["fwd"].mean()
        usual = cg["fwd"].std()
        cg["ex"] = cg["fwd"] - drift
        cg["exn"] = cg["ex"] / usual
        rows.append(cg)
    d = pd.concat(rows)
    d = d.dropna(subset=["ex"])
    cc = d[(d["regime_trend"] == "choppy") & (d["regime_agitation"] == "calm")].copy()
    out = {}
    out["n_cc_cases"] = len(cc)
    def summ(df, key):
        g = df.groupby(key, observed=True)["ex"]
        r = pd.DataFrame({"n": g.size(), "mean_ex": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.size()))})
        return r.round(4)
    cc["rr_q"] = pd.qcut(cc["rr"], 5, labels=False, duplicates="drop")
    out["by_range_quintile"] = summ(cc, "rr_q")
    cc["clv_q"] = pd.qcut(cc["clv"], 5, labels=False, duplicates="drop")
    out["by_closeloc_quintile"] = summ(cc, "clv_q")
    cc["z1_q"] = pd.qcut(cc["z1"], 5, labels=False, duplicates="drop")
    out["by_1day_ret_quintile"] = summ(cc, "z1_q")
    cc["r5_q"] = pd.qcut(cc["r5p"], 5, labels=False, duplicates="drop")
    out["by_5day_past_quintile"] = summ(cc, "r5_q")
    cc["r20_q"] = pd.qcut(cc["r20p"], 5, labels=False, duplicates="drop")
    out["by_20day_past_quintile"] = summ(cc, "r20_q")
    cc["vr_q"] = pd.qcut(cc["vr"], 5, labels=False, duplicates="drop")
    out["by_volume_ratio_quintile"] = summ(cc, "vr_q")
    out["by_weekday"] = summ(cc, "wd")
    out["by_year"] = summ(cc, "yr")
    out["by_coin"] = summ(cc, "coin")
    out["by_window"] = summ(cc, "win")
    # range x direction
    cc["up"] = (cc["r1"] > 0).astype(int)
    cc["wide"] = (cc["rr"] > cc["rr"].median()).astype(int)
    out["wide_x_up"] = summ(cc, ["wide", "up"])
    # regressions
    res = {}
    for v in ["rr", "clv", "z1", "r5p", "r20p", "vr"]:
        s = cc[[v, "exn"]].dropna()
        lr = stats.linregress(s[v], s["exn"])
        res[v] = {"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(s)}
    out["slopes_on_norm_excess"] = pd.DataFrame(res).T.round(4)
    # all regimes comparison for key vars
    res2 = {}
    for (tr, ag), s0 in d.groupby(["regime_trend", "regime_agitation"]):
        for v in ["rr", "r20p", "clv"]:
            s = s0[[v, "exn"]].dropna()
            if len(s) > 30:
                lr = stats.linregress(s[v], s["exn"])
                res2[f"{tr}_{ag}_{v}"] = {"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(s)}
    out["slopes_by_regime"] = pd.DataFrame(res2).T.round(4)
    return out
