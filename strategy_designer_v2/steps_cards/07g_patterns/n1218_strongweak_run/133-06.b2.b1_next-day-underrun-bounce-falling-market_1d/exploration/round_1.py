def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            oth = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b.columns:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    oth.append(oc.pct_change())
            om = pd.concat(oth, axis=1).mean(axis=1) if oth else pd.Series(np.nan, index=b.index)
            r5 = c.pct_change(5)
            oth5 = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b.columns:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    oth5.append(oc.pct_change(5))
            om5 = pd.concat(oth5, axis=1).mean(axis=1) if oth5 else np.nan
            vol = r.rolling(30, min_periods=15).std()
            nxt = c.shift(-1) / c - 1
            nxt3 = c.shift(-3) / c - 1
            df = pd.DataFrame({
                "coin": coin, "w": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r": r, "om": om, "gap": r - om, "gap5": r5 - om5, "om5": om5,
                "vol": vol, "nxt": nxt, "nxt3": nxt3, "pos": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday, "pos_idx": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["nxt"].transform("mean")
    d["ex"] = d["nxt"] - mu
    d = d.dropna(subset=["r", "om", "ex"])
    def tday(s):
        # t over days: sum per day
        g = s.groupby(d.loc[s.index, "day"]).mean()
        return pd.Series({"mean_bps": s.mean()*1e4, "n": len(s), "days": len(g),
                          "t_days": g.mean()/(g.std()/np.sqrt(len(g))) if len(g) > 2 else np.nan})
    out = {}
    # grid of market move x gap quintile
    d["mq"] = pd.qcut(d["om"], 5, labels=False)
    d["gq"] = pd.qcut(d["gap"], 5, labels=False)
    out["ex_bps_by_mktq_x_gapq"] = (d.pivot_table(index="mq", columns="gq", values="ex", aggfunc="mean") * 1e4).round(1)
    out["by_mktq"] = d.groupby("mq")["ex"].apply(lambda s: tday(s)).unstack()
    out["by_gapq"] = d.groupby("gq")["ex"].apply(lambda s: tday(s)).unstack()
    d["g5q"] = pd.qcut(d["gap5"], 5, labels=False)
    out["by_gap5q"] = d.dropna(subset=["gap5"]).groupby("g5q")["ex"].apply(lambda s: tday(s)).unstack()
    d["ex3"] = d["nxt3"] - d.groupby("coin")["nxt3"].transform("mean")
    g3 = d[d["pos_idx"] % 3 == 0].dropna(subset=["ex3", "gap5"])
    out["ex3_by_gap5q_grid3"] = g3.groupby("g5q")["ex3"].apply(lambda s: tday(s)).unstack()
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
    out["by_regime_all"] = d.groupby("reg")["ex"].apply(lambda s: tday(s)).unstack()
    sit = d[(d["om"] < 0) & (d["gap"] < 0)]
    out["situation_by_regime"] = sit.groupby("reg")["ex"].apply(lambda s: tday(s)).unstack()
    out["situation_by_trend"] = sit.groupby("trend")["ex"].apply(lambda s: tday(s)).unstack()
    out["by_weekday"] = d.groupby("wd")["ex"].apply(lambda s: tday(s)).unstack()
    d["vq"] = pd.qcut(d["vol"], 5, labels=False)
    out["sit_by_volq"] = sit.assign(vq=d.loc[sit.index, "vq"]).groupby("vq")["ex"].apply(lambda s: tday(s)).unstack()
    # own return large moves
    d["rq"] = pd.qcut(d["r"] / d["vol"], 10, labels=False)
    out["by_own_scaled_ret_decile"] = d.dropna(subset=["rq"]).groupby("rq")["ex"].apply(lambda s: tday(s)).unstack()
    # market up days, coin behind / ahead
    up = d[d["om"] > 0]
    out["mkt_up_by_gapq"] = up.groupby("gq")["ex"].apply(lambda s: tday(s)).unstack()
    return out
