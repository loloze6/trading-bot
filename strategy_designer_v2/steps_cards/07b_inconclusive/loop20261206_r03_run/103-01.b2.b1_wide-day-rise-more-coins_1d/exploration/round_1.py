def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            rr = rng / rng.rolling(20, min_periods=20).mean() - 1
            up = (b["close"] > b["close"].shift(1)).astype(float)
            up[b["close"].shift(1).isna()] = np.nan
            pos_in_range = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            ret1 = b["close"] / b["close"].shift(1) - 1
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in (1, 3, 5, 10):
                fwd = b["close"].shift(-h) / b["close"] - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "i": idx,
                                  "fwd": fwd.values[idx], "rr": rr.values[idx], "up": up.values[idx],
                                  "pir": pos_in_range.values[idx], "r1": ret1.values[idx],
                                  "fc": b["forecast"].values[idx],
                                  "tr": b["regime_trend"].values[idx], "ag": b["regime_agitation"].values[idx],
                                  "year": yr.values[idx], "ts": b["timestamp"].values[idx]})
                rows.append(d)
    D = pd.concat(rows)
    D = D.dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["sd"] = D.groupby(["coin", "h"])["fwd"].transform("std")
    D["ex"] = D["fwd"] - D["drift"]
    D["z"] = D["ex"] / D["sd"]
    R = D[(D.tr == "rising") & (D.ag == "agitated")].dropna(subset=["rr"]).copy()
    R["day"] = pd.to_datetime(R["ts"]).dt.floor("D")

    def dayt(s, days):
        g = s.groupby(days).sum()
        n = len(s)
        # t of mean with day clustering
        m = s.mean()
        dev = (s - m).groupby(days).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m, m / se if se > 0 else np.nan, n, days.nunique()

    out = {}
    hz = []
    for h in (1, 3, 5, 10):
        r = R[R.h == h]
        sl = stats.linregress(r["rr"], r["ex"])
        wide = r[r.rr > 0]
        narrow = r[r.rr <= 0]
        mw = dayt(wide["ex"], wide["day"])
        mn = dayt(narrow["ex"], narrow["day"])
        hz.append({"h": h, "n": len(r), "slope_t_ols": sl.slope / sl.stderr, "corr": sl.rvalue,
                   "wide_mean_ex": mw[0], "wide_t": mw[1], "wide_n": mw[2],
                   "narrow_mean_ex": mn[0], "narrow_t": mn[1], "narrow_n": mn[2],
                   "wide_strength": wide["z"].mean()})
    out["by_horizon"] = pd.DataFrame(hz)
    r3 = R[R.h == 3].copy()
    r3["q"] = pd.qcut(r3["rr"], 5, labels=False, duplicates="drop")
    out["h3_quintiles_rr"] = r3.groupby("q").agg(n=("ex", "size"), rr=("rr", "mean"), ex=("ex", "mean"), z=("z", "mean"), up=("up", "mean"))
    w3 = r3[r3.rr > 0].copy()
    out["h3_wide_by_up"] = w3.groupby("up").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    w3["pirb"] = pd.cut(w3["pir"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["h3_wide_by_closepos"] = w3.groupby("pirb").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    out["h3_wide_by_coin"] = w3.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    out["h3_wide_by_year"] = w3.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    out["h3_narrow_by_year"] = r3[r3.rr <= 0].groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"))
    w3["r1q"] = pd.qcut(w3["r1"], 4, labels=False)
    out["h3_wide_by_dayret_q"] = w3.groupby("r1q").agg(n=("ex", "size"), r1=("r1", "mean"), ex=("ex", "mean"), z=("z", "mean"))
    r10 = R[R.h == 10].copy()
    r10["q"] = pd.qcut(r10["rr"], 4, labels=False, duplicates="drop")
    out["h10_quartiles_rr"] = r10.groupby("q").agg(n=("ex", "size"), rr=("rr", "mean"), ex=("ex", "mean"), z=("z", "mean"))
    return out
