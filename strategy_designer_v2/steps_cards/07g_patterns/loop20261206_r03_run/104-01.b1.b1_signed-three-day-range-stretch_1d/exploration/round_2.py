def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l = b["close"], b["high"], b["low"]
            b["r1"] = c.pct_change()
            b["ret3"] = c / c.shift(3) - 1
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            mr20 = (h - l).rolling(20).mean()
            b["stretch3"] = (hi3 - lo3) / mr20
            b["loc3"] = (c - lo3) / (hi3 - lo3)
            hi20 = h.rolling(20).max(); lo20 = l.rolling(20).min()
            b["loc20"] = (c - lo20) / (hi20 - lo20)
            b["sig3"] = b["stretch3"] * (2 * b["loc3"] - 1)
            b["fwd5"] = c.shift(-5) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["fc"] = b["forecast"]
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    feats = ["loc20", "loc3", "sig3", "stretch3", "ret3", "fc"]
    res = []
    for off in range(5):
        G = A[(A["pos"] % 5) == off].copy()
        drift = G.groupby("coin")["fwd5"].mean()
        G["ex5"] = G["fwd5"] - G["coin"].map(drift)
        R = G[G["inreg"]].dropna(subset=["ex5"])
        for f in feats:
            d = R.dropna(subset=[f])
            if len(d) < 30: continue
            sl = stats.linregress(d[f], d["ex5"])
            q = pd.qcut(d[f].rank(method="first"), 5, labels=False)
            top = d["ex5"][q == 4]; bot = d["ex5"][q == 0]
            res.append({"off": off, "feat": f, "n": len(d), "slope_t": sl.slope / sl.stderr,
                        "top_mean": top.mean(), "bot_mean": bot.mean(),
                        "welch": stats.ttest_ind(top, bot, equal_var=False).statistic})
    res = pd.DataFrame(res)
    out["offsets"] = res.round(4)
    out["offsets_mean_by_feat"] = res.groupby("feat")[["slope_t", "welch", "top_mean", "bot_mean"]].mean().round(4)
    # loc20 by window-year (grid 0)
    G = A[(A["pos"] % 5) == 0].copy()
    drift = G.groupby("coin")["fwd5"].mean()
    G["ex5"] = G["fwd5"] - G["coin"].map(drift)
    R = G[G["inreg"]].dropna(subset=["ex5", "loc20"]).copy()
    R["hi"] = R["loc20"] >= R["loc20"].median()
    out["loc20_half_by_year"] = R.groupby(["year", "hi"])["ex5"].agg(["size", "mean"]).unstack().round(4)
    out["loc20_half_by_coin"] = R.groupby(["coin", "hi"])["ex5"].agg(["size", "mean"]).unstack().round(4)
    # stretch3 x loc20 terciles
    R["sq"] = pd.qcut(R["stretch3"], 3, labels=False)
    R["lq"] = pd.qcut(R["loc20"], 3, labels=False)
    out["stretch_x_loc20"] = R.groupby(["lq", "sq"])["ex5"].agg(["size", "mean"]).unstack().round(4)
    return out
