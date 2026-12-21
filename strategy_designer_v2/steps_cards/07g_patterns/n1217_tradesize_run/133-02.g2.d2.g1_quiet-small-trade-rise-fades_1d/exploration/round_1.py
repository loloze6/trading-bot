def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    allret = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            v = b["volume"].astype(float); tc = b["trade_count"].astype(float)
            ats = v / tc.replace(0, np.nan)
            size3 = v.rolling(3).sum() / tc.rolling(3).sum()
            size30 = v.rolling(30).sum() / tc.rolling(30).sum()
            b["size_dev"] = np.log(size3 / size30)
            b["cnt_dev"] = np.log(tc.rolling(3).mean() / tc.shift(1).rolling(30).mean())
            b["ret3"] = c / c.shift(3) - 1
            b["ret1"] = c / c.shift(1) - 1
            b["vol20"] = b["ret1"].rolling(20).std()
            b["z3"] = b["ret3"] / (b["vol20"] * np.sqrt(3))
            b["fwd"] = c.shift(-H) / c - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            g = b.iloc[::H]
            rows.append(g)
            allret.append(b["fwd"].iloc[::H].dropna())
    d = pd.concat(rows, ignore_index=True)
    drift = pd.concat(allret).mean()
    d["ex"] = d["fwd"] - drift
    d = d.dropna(subset=["ex", "size_dev", "cnt_dev", "z3"])
    out = {"n_grid_cases": len(d), "drift10": round(drift, 4)}
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex": g["ex"].mean(), "t": g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g))) if len(g) > 2 else np.nan})
    d["size_q"] = pd.qcut(d["size_dev"], 5, labels=False)
    d["cnt_q"] = pd.qcut(d["cnt_dev"], 5, labels=False)
    d["z3_q"] = pd.qcut(d["z3"], 5, labels=False)
    out["by_size_quintile"] = d.groupby("size_q").apply(summ)
    out["by_count_quintile"] = d.groupby("cnt_q").apply(summ)
    out["by_z3_quintile"] = d.groupby("z3_q").apply(summ)
    out["size_x_ret_sign"] = d.groupby(["size_q", d["ret3"] > 0]).apply(summ)
    out["cnt_x_ret_sign"] = d.groupby(["cnt_q", d["ret3"] > 0]).apply(summ)
    d["reg"] = d["regime_trend"].astype(str) + "_" + d["regime_agitation"].astype(str)
    out["by_regime"] = d.groupby("reg").apply(summ)
    out["regime_x_z3_q"] = d.groupby(["reg", "z3_q"]).apply(summ).query("n>=15")
    sit = d[(d["ret3"] > 0) & (d["size_dev"] < 0) & (d["cnt_dev"] <= 0)]
    out["situation_by_regime"] = sit.groupby("reg").apply(summ)
    out["situation_all"] = summ(sit)
    out["held_short_vs_not"] = d.groupby(d["pos"] < 0).apply(summ)
    # book daily returns by regime when in position
    dd = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            r = b["close"].pct_change().shift(-1)
            p = b["postRebalance_current_allocation"].astype(float)
            dd.append(pd.DataFrame({"g": p * r, "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str), "inpos": p != 0, "coin": coin}))
    dd = pd.concat(dd).dropna()
    dd = dd[dd["inpos"]]
    out["book_gain_by_regime_bps"] = dd.groupby("reg")["g"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    out["book_gain_by_coin_bps"] = dd.groupby("coin")["g"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    out["by_weekday"] = d.groupby("wd").apply(summ)
    return out
