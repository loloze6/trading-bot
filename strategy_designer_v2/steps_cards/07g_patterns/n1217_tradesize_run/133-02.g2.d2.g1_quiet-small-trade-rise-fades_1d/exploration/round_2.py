def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []; allret = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            v = b["volume"].astype(float); tc = b["trade_count"].astype(float)
            size3 = v.rolling(3).sum() / tc.rolling(3).sum()
            size30 = v.shift(3).rolling(30).sum() / tc.shift(3).rolling(30).sum()
            b["size_dev"] = np.log(size3 / size30)
            b["cnt_dev"] = np.log(tc.rolling(3).mean() / tc.shift(3).rolling(30).mean())
            b["ret3"] = c / c.shift(3) - 1
            r1 = c.pct_change()
            b["z3"] = b["ret3"] / (r1.rolling(20).std() * np.sqrt(3))
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd3"] = c.shift(-3) / c - 1
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w; b["wn"] = int(w[1:])
            rows.append(b.iloc[::H]); allret.append(b["fwd"].iloc[::H].dropna())
    d = pd.concat(rows, ignore_index=True)
    drift = pd.concat(allret).mean()
    d["ex"] = d["fwd"] - drift
    d = d.dropna(subset=["ex", "size_dev", "cnt_dev", "z3"]).copy()
    d["sgn"] = np.sign(d["ret3"])
    d["sex"] = d["ex"] * d["sgn"]          # move-following excess
    def ct(g, col="sex"):
        s = (g[col] - g[col].mean()).groupby(g["day"]).sum()
        G = len(s)
        if G < 3: return pd.Series({"n": len(g), "days": G, "mean": g[col].mean(), "t_day": np.nan})
        se = np.sqrt((s**2).sum() * G / (G - 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean": g[col].mean(), "t_day": g[col].mean() / se})
    out = {"n": len(d)}
    d["cq"] = pd.qcut(d["cnt_dev"], 5, labels=False)
    out["follow_by_count_q"] = d.groupby("cq").apply(ct)
    hi = d[d["cq"] == 4]
    out["countsurge_follow_by_side"] = hi.groupby(hi["sgn"] > 0).apply(ct)
    hi = hi.copy(); hi["half"] = np.where(hi["wn"] <= 14, "w<=14", "w15-18")
    out["countsurge_follow_by_windows"] = hi.groupby("half").apply(ct)
    out["countsurge_follow_by_absz3_half"] = hi.groupby(hi["z3"].abs() > hi["z3"].abs().median()).apply(ct)
    # graded: signed product of count dev and z3
    d["score"] = d["cnt_dev"].clip(lower=0) * d["z3"]
    d["sq"] = pd.qcut(d["score"].rank(method="first"), 5, labels=False)
    out["ex_by_countsurge_x_z3_score_q"] = d.groupby("sq").apply(lambda g: ct(g, "ex"))
    out["corr_score_ex"] = round(d[["score", "ex"]].corr().iloc[0, 1], 3)
    # brief's crowd situation: count up & size down
    d["crowd"] = (d["cnt_dev"] > 0) & (d["size_dev"] < 0)
    d["whale"] = (d["size_dev"] > 0)
    out["follow_crowd_whale"] = d.groupby(["crowd", "whale"]).apply(ct)
    out["countsurge_by_size_sign"] = hi.groupby(hi["size_dev"] > 0).apply(ct)
    tr = d["regime_trend"].astype(str)
    out["countsurge_follow_by_trend"] = hi.groupby(hi["regime_trend"].astype(str)).apply(ct)
    out["countsurge_follow_by_coin"] = hi.groupby("coin").apply(ct)
    out["ex_by_trend_day_t"] = d.groupby(tr).apply(lambda g: ct(g, "ex"))
    # saturday check with offset grids (all bars, non-overlapping by weekday? use every bar, report counts)
    allb = pd.concat([b for b in rows])
    out["weekday_by_window_half_sat"] = d[d["wd"] == 5].groupby(np.where(d.loc[d["wd"] == 5, "wn"] <= 14, "early", "late")).apply(lambda g: ct(g, "ex"))
    return out
