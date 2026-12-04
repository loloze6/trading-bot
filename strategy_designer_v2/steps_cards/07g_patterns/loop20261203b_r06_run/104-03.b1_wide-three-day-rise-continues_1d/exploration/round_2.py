def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    def build(H, off=0):
        rows = []
        for coin, wins in data["bars"].items():
            allg = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"]; hi = b["high"]; lo = b["low"]
                rng = (hi - lo) / c
                d = pd.DataFrame({
                    "fwd": c.shift(-H) / c - 1,
                    "r3": c / c.shift(3) - 1,
                    "r5": c / c.shift(5) - 1,
                    "r3n": (c / c.shift(3) - 1) / (rng.rolling(20).mean() * np.sqrt(3)),
                    "dist_hi20": c / hi.rolling(20).max() - 1,
                    "dist_hi10": c / hi.rolling(10).max() - 1,
                    "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                    "fc": b["forecast"], "coin": coin, "win": w,
                    "yr": pd.to_datetime(b["timestamp"]).dt.year,
                })
                g = d.iloc[off::H]
                allg.append(g[g["fwd"].notna()])
            G = pd.concat(allg)
            G["ex"] = G["fwd"] - G["fwd"].mean()
            rows.append(G)
        return pd.concat(rows)
    res = []
    for H in [3, 5, 10]:
        for off in range(min(H, 5)):
            D = build(H, off); R = D[D["ra"]]
            for f in ["r3", "r5", "r3n", "dist_hi20", "dist_hi10"]:
                x = R[[f, "ex"]].dropna()
                sl = stats.linregress(x[f], x["ex"])
                res.append({"H": H, "off": off, "feat": f, "n": len(x), "t": sl.slope / sl.stderr})
    T = pd.DataFrame(res)
    out["slope t by horizon/offset"] = T.pivot_table(index=["feat", "H"], columns="off", values="t").round(2)
    D = build(5, 0); R = D[D["ra"]].dropna(subset=["r3", "ex"])
    R["q"] = pd.qcut(R["r3"].rank(method="first"), 5, labels=False)
    out["r3 quintiles 5d ex RA"] = R.groupby("q").agg(n=("ex", "size"), r3=("r3", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean")).round(4)
    R["half"] = np.where(R["r3"] > R["r3"].median(), "hi", "lo")
    out["r3 hi-lo by window"] = R.groupby(["win", "half"])["ex"].mean().unstack().round(4)
    out["r3 hi-lo by coin"] = R.groupby(["coin", "half"])["ex"].mean().unstack().round(4)
    out["r3 hi-lo by year"] = R.groupby(["yr", "half"])["ex"].mean().unstack().round(4)
    # book on RA days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = b.assign(day=pd.to_datetime(b["timestamp"]).dt.floor("D")).groupby("day").last()
            d = d.copy(); d["day"] = pd.to_datetime(d["day"])
            d = d.merge(reg[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]].shift(1),
                        left_on="day", right_index=True, how="left")
            d["coin"] = coin; d["win"] = w
            dd.append(d)
    DD = pd.concat(dd)
    DD["ra"] = (DD["regime_trend"] == "rising") & (DD["regime_agitation"] == "agitated")
    B = DD[DD["ra"]].dropna(subset=["book_return"])
    B["wd"] = B["day"].dt.weekday
    out["book RA by weekday"] = B.groupby("wd")["book_return"].agg(["count", "mean"]).round(5)
    out["book RA held vs flat coin ret"] = B.assign(held=B["postRebalance_current_allocation"].abs() > 0.01).groupby("held")[["coin_return", "book_return"]].agg(["count", "mean"]).round(5)
    return out
