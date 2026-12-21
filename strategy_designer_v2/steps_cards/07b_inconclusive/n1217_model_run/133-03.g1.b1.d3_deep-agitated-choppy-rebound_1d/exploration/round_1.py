def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allret.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std()
            sf = (-r / sd).clip(lower=0)
            hv = b.get("debug_info.components.scaled_fall.last_history_value")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for i in range(len(b)):
                row = dict(coin=coin, win=w, year=yr[i], pos=i, ret=r[i], sf=sf[i],
                           trend=b["regime_trend"][i], agit=b["regime_agitation"][i],
                           fc=b["forecast"][i], alloc=b["postRebalance_current_allocation"][i],
                           sd=sd[i], mu=mu)
                for h in (1, 2, 3, 5):
                    row[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < len(b) else np.nan
                rows.append(row)
    d = pd.DataFrame(rows)
    d["day"] = d["win"] + "_" + d["pos"].astype(str)
    d["reg"] = d["trend"] + " " + d["agit"]
    down = d[(d["ret"] < 0) & d["sf"].notna()].copy()
    for h in (1, 2, 3, 5):
        down[f"x{h}"] = down[f"f{h}"] - h * down["mu"]
    def summ(g, h=1):
        g = g[g["pos"] % h == 0].dropna(subset=[f"x{h}"])
        x = g[f"x{h}"]
        n = len(x)
        if n < 3: return pd.Series(dict(n=n))
        return pd.Series(dict(n=n, mean_pct=100 * x.mean(), t=x.mean() / (x.std() / np.sqrt(n)), hit=(x > 0).mean()))
    out = {}
    ca = down[down["reg"] == "choppy agitated"]
    out["by_regime_1d"] = down.groupby("reg").apply(summ)
    out["CA_by_horizon"] = pd.DataFrame({h: summ(ca, h) for h in (1, 2, 3, 5)}).T
    out["CA_by_coin"] = ca.groupby("coin").apply(summ)
    out["CA_by_year"] = ca.groupby("year").apply(summ)
    ca = ca.copy()
    ca["q"] = pd.qcut(ca["sf"], 4, labels=False, duplicates="drop")
    out["CA_by_fallquartile_1d"] = ca.groupby("q").apply(summ)
    out["CA_by_fallquartile_3d"] = ca.groupby("q").apply(lambda g: summ(g, 3))
    out["CA_sf_by_q"] = ca.groupby("q")["sf"].agg(["min", "max"])
    down["q"] = pd.qcut(down["sf"], 4, labels=False, duplicates="drop")
    out["ALL_down_by_fallquartile_1d"] = down.groupby("q").apply(summ)
    out["agitated_any_by_q"] = down[down["agit"] == "agitated"].groupby("q").apply(summ)
    out["choppy_any_by_q"] = down[down["trend"] == "choppy"].groupby("q").apply(summ)
    return out
