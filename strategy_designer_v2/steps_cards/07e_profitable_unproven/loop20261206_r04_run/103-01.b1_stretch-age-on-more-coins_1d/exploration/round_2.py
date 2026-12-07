def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    out = {}
    bars = data["bars"]
    def raw_age(x):
        try:
            d = x if isinstance(x, dict) else ast.literal_eval(x) if isinstance(x, str) else None
            return d["stretch_age"]["last_history_value"]
        except Exception:
            return np.nan
    recs = []; posrec = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            ra = b["debug_info.components"].map(raw_age).values if "debug_info.components" in b else np.full(len(b), np.nan)
            pos = b["postRebalance_current_allocation"].values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(len(b) - 1):
                if reg[i]:
                    posrec.append((c, w, ra[i], pos[i], cl[i+1]/cl[i]-1))
            for h in [1, 5, 10]:
                for i in range(0, len(b) - h, h):
                    recs.append((c, w, yr[i], h, reg[i], ra[i], cl[i+h]/cl[i]-1))
    G = pd.DataFrame(recs, columns=["coin", "win", "year", "h", "reg", "age", "ret"])
    G["drift"] = G.groupby(["coin", "h"])["ret"].transform("mean")
    G["ex"] = G["ret"] - G["drift"]
    Rg = G[G.reg & G.age.notna()].copy()
    out["raw_age_desc"] = Rg[Rg.h == 1]["age"].describe()
    res = []
    for h, g in Rg.groupby("h"):
        g = g.copy()
        g["ageq"] = pd.qcut(g["age"].rank(method="first"), 3, labels=["young", "mid", "old"])
        for q, gg in g.groupby("ageq"):
            res.append({"h": h, "age": q, "n": len(gg), "age_mean": gg.age.mean(), "ex_pct": gg.ex.mean()*100, "t_ex": gg.ex.mean()/gg.ex.std()*np.sqrt(len(gg))})
        rho, p = stats.spearmanr(g.age, g.ex)
        res.append({"h": h, "age": "spearman", "n": len(g), "age_mean": rho, "ex_pct": p, "t_ex": np.nan})
    out["raw_age_terciles"] = pd.DataFrame(res)
    g1 = Rg[Rg.h == 1].copy()
    g1["old"] = g1["age"] > g1["age"].median()
    out["h1_by_window_old_minus_young"] = g1.groupby(["win", "old"])["ex"].agg(["size", "mean"]).unstack()
    out["h1_by_coin_old_minus_young"] = g1.groupby(["coin", "old"])["ex"].agg(["size", "mean"]).unstack()
    out["h1_spearman_excl_w17"] = pd.Series(stats.spearmanr(g1[g1.win != "w17"].age, g1[g1.win != "w17"].ex), index=["rho", "p"])
    g5 = Rg[Rg.h == 5].copy(); g5["old"] = g5["age"] > g5["age"].median()
    out["h5_by_window"] = g5.groupby(["win", "old"])["ex"].agg(["size", "mean"]).unstack()
    P = pd.DataFrame(posrec, columns=["coin", "win", "age", "pos", "nr"]).dropna()
    P["ageq"] = pd.qcut(P["age"].rank(method="first"), 3, labels=["young", "mid", "old"])
    P["gain"] = P["pos"] * P["nr"]
    out["book_by_age"] = P.groupby("ageq").agg(n=("pos", "size"), pos=("pos", "mean"), coin_bps=("nr", lambda x: x.mean()*1e4), gain_bps=("gain", lambda x: x.mean()*1e4), gain_sum=("gain", "sum"))
    return out
