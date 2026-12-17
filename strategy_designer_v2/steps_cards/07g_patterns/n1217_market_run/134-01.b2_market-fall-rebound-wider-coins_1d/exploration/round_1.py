def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 40: continue
            d = pd.DataFrame()
            d["ts"] = pd.to_datetime(b["timestamp"], utc=True)
            d["coin"] = coin; d["win"] = w
            c = b["close"].astype(float)
            d["r"] = c.pct_change()
            d["fwd1"] = c.shift(-1) / c - 1
            d["fwd3"] = c.shift(-3) / c - 1
            m = b["market_return"].astype(float)
            d["m"] = m
            sw = m.abs().shift(1).rolling(30, min_periods=20).mean()
            d["mz"] = m / sw
            own_sw = np.log(c).diff().abs().shift(1).rolling(30, min_periods=20).mean()
            d["oz"] = np.log(c).diff() / own_sw
            d["resid"] = np.log(c).diff() - m
            d["rz"] = d["resid"] / own_sw
            d["volq"] = np.log(c).diff().rolling(30).std()
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            d["fc"] = b["forecast"].astype(float)
            d["trend"] = b["regime_trend"]; d["agit"] = b["regime_agitation"]
            d["gap"] = b["open"].astype(float) / c.shift(1) - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D["fwd1"].mean()
    D["x1"] = D["fwd1"] - drift
    D["day"] = D["ts"].dt.floor("D")
    D = D.dropna(subset=["x1", "mz"])
    def summ(g, col="x1"):
        dd = g.groupby("day")[col].mean()
        n = len(dd)
        mu = dd.mean(); sd = dd.std(ddof=1)
        return pd.Series({"n_cases": len(g), "days": n, "mean_pct": 100*g[col].mean(),
                          "t_day": mu/(sd/np.sqrt(n)) if n > 2 and sd > 0 else np.nan})
    out = {}
    out["drift_pct"] = 100*drift
    D["mzb"] = pd.cut(D["mz"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf])
    out["by_market_z"] = D.groupby("mzb", observed=True).apply(summ)
    D["ozb"] = pd.cut(D["oz"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf])
    out["by_own_z"] = D.groupby("ozb", observed=True).apply(summ)
    D["rzb"] = pd.cut(D["rz"], [-np.inf, -1.5, -0.5, 0, 0.5, 1.5, np.inf])
    out["by_resid_z"] = D.groupby("rzb", observed=True).apply(summ)
    D["reg"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    fall = D[D["mz"] < 0]
    out["market_fall_by_regime"] = fall.groupby("reg").apply(summ)
    out["market_rise_by_regime"] = D[D["mz"] > 0].groupby("reg").apply(summ)
    D["wd"] = D["ts"].dt.dayofweek
    out["by_weekday"] = D.groupby("wd").apply(summ)
    D["year"] = D["ts"].dt.year
    out["market_fall_deep_by_year"] = D[D["mz"] < -1.5].groupby("year").apply(summ)
    D["vq"] = D.groupby("coin")["volq"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["deep_fall_by_volq"] = D[D["mz"] < -1.5].groupby("vq").apply(summ)
    out["all_by_volq"] = D.groupby("vq").apply(summ)
    return out
