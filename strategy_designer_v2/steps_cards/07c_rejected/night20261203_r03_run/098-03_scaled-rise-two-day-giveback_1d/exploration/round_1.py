def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(30, min_periods=20).mean().shift(0)
            b["sr"] = r1 / r1.abs().rolling(30, min_periods=20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            b["rng_s"] = (b["high"]-b["low"])/b["close"] / mabs
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["fc"] = b.get("debug_info.components.scaled_rise.post_pipeline_value")
            rows.append(b[["coin","win","pos","year","day","sr","cl","rng_s","f1","f2","f3","f5","rc","fc"]])
    d = pd.concat(rows)
    # normal drift per coin per horizon on own grid
    out = {}
    drift = {}
    for h in (1,2,3,5):
        g = d[d["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1,2,3,5):
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift[h])
    rc = d[d["rc"]].copy()
    g2 = rc[rc["pos"] % 2 == 0].dropna(subset=["sr","x2"])
    g2["srq"] = pd.qcut(g2["sr"], 5, labels=False)
    def summ(df, col, by):
        t = df.groupby(by)[col].agg(["count","mean","std"])
        t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
        return t.round(4)
    out["x2 by scaled-rise quintile (rc, grid2)"] = summ(g2, "x2", "srq")
    out["sr range per quintile"] = g2.groupby("srq")["sr"].agg(["min","max"]).round(2)
    up = g2[g2["sr"] > 0].dropna(subset=["cl"]).copy()
    up["clq"] = pd.qcut(up["cl"], 4, labels=False)
    up["srq2"] = pd.qcut(up["sr"], 3, labels=False)
    out["up days x2 by srtercile x close-loc quartile mean"] = up.groupby(["srq2","clq"])["x2"].mean().unstack().round(4)
    out["up days x2 by srtercile x close-loc quartile count"] = up.groupby(["srq2","clq"])["x2"].count().unstack()
    # horizons for top quintile up days
    res = {}
    for h in (1,2,3,5):
        gh = rc[rc["pos"] % h == 0].dropna(subset=["sr", f"x{h}"])
        top = gh[gh["sr"] > gh["sr"].quantile(0.8)][f"x{h}"]
        bot = gh[gh["sr"] < gh["sr"].quantile(0.2)][f"x{h}"]
        rest = gh[(gh["sr"] <= gh["sr"].quantile(0.8))][f"x{h}"]
        res[h] = {"top_n": len(top), "top_mean": top.mean(), "bot_mean": bot.mean(),
                  "top_minus_rest_t": stats.ttest_ind(top, rest, equal_var=False).statistic,
                  "corr_sr": gh["sr"].corr(gh[f"x{h}"])}
    out["by horizon (rc)"] = pd.DataFrame(res).T.round(4)
    out["x2 top-quintile by coin"] = summ(g2[g2["srq"]==4], "x2", "coin")
    out["x2 all rc by coin"] = summ(g2, "x2", "coin")
    out["x2 top-quintile by year"] = summ(g2[g2["srq"]==4], "x2", "year")
    out["x2 all rc by year"] = summ(g2, "x2", "year")
    # range-scaled (wide day) among up days
    up["rq"] = pd.qcut(up["rng_s"], 4, labels=False)
    out["up days x2 by range quartile"] = summ(up, "x2", "rq")
    out["mean f2 rc all (raw)"] = float(g2["f2"].mean())
    return out
