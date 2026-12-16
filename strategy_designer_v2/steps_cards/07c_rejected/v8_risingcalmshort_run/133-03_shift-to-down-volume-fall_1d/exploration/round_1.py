def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            down = (c < c.shift(1)).astype(float)
            dv = v * down
            out = {}
            for p, q in [(5, 20), (3, 10), (10, 30)]:
                s_recent = dv.rolling(p).sum() / v.rolling(p).sum()
                s_prior = (dv.shift(p).rolling(q).sum() / v.shift(p).rolling(q).sum())
                out[f"sh{p}_{q}"] = s_recent - s_prior
                out[f"lv{p}"] = s_recent
            df = pd.DataFrame(out)
            df["coin"] = coin; df["win"] = w
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year
            df["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            df["trend"] = b["regime_trend"]; df["agit"] = b["regime_agitation"]
            df["pos"] = np.arange(len(b))
            df["ret5"] = c / c.shift(5) - 1
            for h in [1, 2, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    res = {}
    # coin mean h-return over all windows, on grid
    for h in [1, 2, 5, 10]:
        g = D[(D.pos % h == 0)].dropna(subset=[f"f{h}"])
        mu = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(mu)
    # correlation of shift vs excess return in rising calm, per horizon & variant
    tab = []
    for h in [1, 2, 5, 10]:
        g = D[(D.pos % h == 0) & D.rc]
        for var in ["sh5_20", "sh3_10", "sh10_30", "lv5", "lv10"]:
            gg = g.dropna(subset=[var, f"x{h}"])
            r, p = stats.pearsonr(gg[var], gg[f"x{h}"])
            tab.append({"h": h, "var": var, "n": len(gg), "corr": r, "t": r*np.sqrt((len(gg)-2)/(1-r*r))})
    res["corr_risingcalm"] = pd.DataFrame(tab)
    # quintiles of sh5_20, rising calm, h=2 and 5
    for h in [2, 5]:
        g = D[(D.pos % h == 0) & D.rc].dropna(subset=["sh5_20", f"x{h}"]).copy()
        g["q"] = pd.qcut(g["sh5_20"], 5, labels=False)
        res[f"quint_sh5_20_h{h}"] = g.groupby("q")[f"x{h}"].agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
        g["q2"] = pd.qcut(g["lv5"], 5, labels=False)
        res[f"quint_lv5_h{h}"] = g.groupby("q2")[f"x{h}"].agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    # other regimes, h=2 corr of sh5_20
    tab = []
    g = D[(D.pos % 2 == 0)].dropna(subset=["sh5_20", "x2"])
    for (t, a), gg in g.groupby(["trend", "agit"]):
        if len(gg) > 50:
            r, _ = stats.pearsonr(gg["sh5_20"], gg["x2"])
            tab.append({"trend": t, "agit": a, "n": len(gg), "corr": r, "t": r*np.sqrt((len(gg)-2)/(1-r*r))})
    res["corr_by_regime_h2"] = pd.DataFrame(tab)
    # per coin and per year in rising calm, h=2: mean excess for shift>0
    g = D[(D.pos % 2 == 0) & D.rc].dropna(subset=["sh5_20", "x2"])
    res["coin_h2_shiftpos"] = g[g.sh5_20 > 0].groupby("coin")["x2"].agg(["count", "mean"])
    res["year_h2_shiftpos"] = g[g.sh5_20 > 0].groupby("year")["x2"].agg(["count", "mean"])
    res["rc_mean_excess_h2_all"] = float(g["x2"].mean())
    res["rc_raw_mean_f2"] = float(g["f2"].mean())
    # 5-day past return in rising calm vs next 2/5 days
    tab = []
    for h in [2, 5]:
        gg = D[(D.pos % h == 0) & D.rc].dropna(subset=["ret5", f"x{h}"]).copy()
        gg["q"] = pd.qcut(gg["ret5"], 5, labels=False)
        s = gg.groupby("q")[f"x{h}"].agg(["count", "mean"]); s["h"] = h
        tab.append(s.reset_index())
    res["ret5_quint"] = pd.concat(tab)
    return res
