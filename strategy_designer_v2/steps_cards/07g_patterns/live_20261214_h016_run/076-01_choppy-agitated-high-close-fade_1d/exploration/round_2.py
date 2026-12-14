def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l).replace(0, np.nan)
            b["cl"] = 2*(c-l)/rng - 1
            b["r1"] = c.pct_change()
            b["vol20"] = b["r1"].rolling(20).std()
            b["z1"] = b["r1"]/b["vol20"].shift(1)
            b["width"] = (h-l)/c
            b["wz"] = b["width"]/b["width"].rolling(20).mean()
            b["upper_wick"] = (h - np.maximum(o, c))/rng
            b["nxt"] = c.shift(-1)/c - 1
            b["nxt2"] = c.shift(-2)/c - 1
            b["nxt3"] = c.shift(-3)/c - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["coin"] = coin; b["win"] = w
            b["day"] = b["ts"].dt.floor("D")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    drift1 = d.groupby("coin")["nxt"].mean()
    out = {}
    ca = d[(d.regime_trend=="choppy")&(d.regime_agitation=="agitated")].dropna(subset=["nxt"]).copy()
    ca["sex"] = -(ca["nxt"] - ca["coin"].map(drift1))
    def tday(s, days):
        s = s.dropna(); days = days.loc[s.index]
        g = pd.DataFrame({"v": s - s.mean(), "d": days}).groupby("d")["v"].sum()
        se = np.sqrt((g**2).sum())/len(s)
        return s.mean()/se if se > 0 else np.nan
    out["CA mean short excess bps, t"] = pd.Series({"mean": ca["sex"].mean()*1e4, "t": tday(ca["sex"], ca["day"]), "n": len(ca)})
    # deciles of cl
    ca["dq"] = pd.qcut(ca["cl"].rank(method="first"), 10, labels=False)
    out["CA cl decile"] = ca.groupby("dq").apply(lambda g: pd.Series({"lo": g.cl.min(), "n": len(g),
        "sex_bps": g.sex.mean()*1e4, "t": tday(g.sex, g.day),
        "nxt2_short_bps": -g.nxt2.mean()*1e4, "nxt3_short_bps": -g.nxt3.mean()*1e4,
        "book_gain_bps": (g.pos*g.nxt).mean()*1e4}))
    # interaction: cl upper half x size of the day's move (z1)
    up = ca[ca.cl > 0].dropna(subset=["z1"]).copy()
    up["zq"] = pd.qcut(up["z1"].rank(method="first"), 3, labels=False)
    up["cq"] = pd.qcut(up["cl"].rank(method="first"), 3, labels=False)
    out["CA upper-half: cl tercile x z1 tercile, short excess bps"] = up.pivot_table(index="cq", columns="zq", values="sex", aggfunc="mean")*1e4
    out["CA upper-half: counts"] = up.pivot_table(index="cq", columns="zq", values="sex", aggfunc="count")
    # graded score: cl * z1 positive part
    up["score"] = up["cl"].clip(lower=0) * up["z1"].clip(lower=0)
    up["sq"] = pd.qcut(up["score"].rank(method="first"), 4, labels=False)
    out["CA upper-half score quartile"] = up.groupby("sq").apply(lambda g: pd.Series({"lo": g.score.min(), "n": len(g), "sex_bps": g.sex.mean()*1e4, "t": tday(g.sex, g.day)}))
    # upper wick within upper-half closes
    up["wq"] = pd.qcut(up["upper_wick"].rank(method="first"), 3, labels=False)
    out["CA upper-half upper_wick tercile"] = up.groupby("wq").apply(lambda g: pd.Series({"lo": g.upper_wick.min(), "n": len(g), "sex_bps": g.sex.mean()*1e4, "t": tday(g.sex, g.day)}))
    # z1 quintile in CA overall
    cz = ca.dropna(subset=["z1"]).copy()
    cz["q"] = pd.qcut(cz["z1"].rank(method="first"), 5, labels=False)
    out["CA z1 quintile"] = cz.groupby("q").apply(lambda g: pd.Series({"lo": g.z1.min(), "n": len(g), "sex_bps": g.sex.mean()*1e4, "t": tday(g.sex, g.day), "nxt3_short_bps": -g.nxt3.mean()*1e4}))
    # by window halves for top-decile cl stability
    top = ca[ca.dq == 9]
    out["top cl decile by coin"] = top.groupby("coin")["sex"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*1e4)
    out["top cl decile by year"] = top.groupby(top.ts.dt.year)["sex"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*1e4)
    return out
