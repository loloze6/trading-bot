def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def build(H, off=0):
        rows = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(b) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            dr = np.mean(allr)
            for w, b in wins.items():
                b = b.reset_index(drop=True).copy()
                c = b["close"]; r = c.pct_change()
                b["std20"] = r.rolling(20).std()
                b["width"] = (b["high"] - b["low"]) / c / b["std20"]
                b["r1z"] = r / b["std20"]
                b["r20"] = c / c.shift(20) - 1
                b["r5"] = c / c.shift(5) - 1
                b["dd20"] = c / c.rolling(20).max() - 1
                b["dd20z"] = b["dd20"] / (b["std20"] * np.sqrt(20))
                b["hi60"] = c / c.rolling(60).max() - 1
                b["r60"] = c / c.shift(60) - 1
                b["fwd"] = c.shift(-H) / c - 1 - dr
                b["ts"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
                g = b.iloc[np.arange(off, len(b), H)]
                g = g[(g["regime_trend"] == "rising") & (g["regime_agitation"] == "agitated")]
                rows.append(g.assign(coin=coin, win=w))
        return pd.concat(rows).dropna(subset=["fwd"])
    def slope(x, f):
        x = x.dropna(subset=[f])
        rk = x[f].rank(pct=True) - 0.5
        y = x["fwd"] - x["fwd"].mean()
        beta = (rk * y).sum() / (rk ** 2).sum()
        e = y - beta * rk
        sc = (rk * e).groupby(x["ts"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (rk ** 2).sum()
        return beta, beta / se, len(x)
    res = []
    for H in [3, 5, 10, 20]:
        for off in range(min(H, 5)):
            d = build(H, off)
            for f in ["dd20", "dd20z", "r5", "r20", "hi60", "r60", "width"]:
                b_, t_, n_ = slope(d, f)
                res.append((H, off, f, n_, round(b_, 4), round(t_, 2)))
    R = pd.DataFrame(res, columns=["H", "off", "f", "n", "beta", "t"])
    out["slope_mean_over_offsets"] = R.groupby(["f", "H"])[["n", "beta", "t"]].mean().round(3)
    out["slope_min_t_over_offsets"] = R.groupby(["f", "H"])["t"].agg(["min", "max"]).round(2)
    # top dd20 quintile vs rest at 5d and 10d, by coin and year
    for H in [5, 10]:
        d = build(H, 0)
        d = d.dropna(subset=["dd20z"])
        d["q"] = pd.qcut(d["dd20z"], 5, labels=False)
        out[f"dd20z_q_H{H}"] = d.groupby("q")["fwd"].agg(["count", "mean", "std"]).round(4)
        d["top"] = (d["q"] == 4)
        out[f"top_vs_rest_by_coin_H{H}"] = d.groupby(["coin", "top"])["fwd"].mean().unstack().round(4)
        out[f"top_vs_rest_by_year_H{H}"] = d.groupby([pd.to_datetime(d["ts"]).dt.year, "top"])["fwd"].mean().unstack().round(4)
    # book: daily returns on rising agitated days, best/worst days context
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            b = data["bars"][coin][w]
            x = x.copy()
            x["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values[:len(x)] if len(b) == len(x) else np.nan
            dd.append(x.assign(coin=coin))
    D = pd.concat(dd)
    D = D.dropna(subset=["book_return"])
    out["book_mean_bps_by_coin"] = (D.groupby("coin")["book_return"].agg(["count", "mean"]) * [1, 1e4]).round(2)
    return out
