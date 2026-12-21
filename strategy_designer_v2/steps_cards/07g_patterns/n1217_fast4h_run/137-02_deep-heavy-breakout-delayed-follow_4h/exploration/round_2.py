def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 50:
                continue
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            v = b["volume"].astype(float)
            prevhi = hi.shift(1).rolling(6).max()
            rng = (hi - lo).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            r1 = c.pct_change()
            vol30 = r1.rolling(30).std()
            pos = np.arange(len(b))
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "pos": pos,
                "depth": (c - prevhi) / rng, "vr": vr,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "f6": c.shift(-6) / c - 1, "f12": c.shift(-12) / c - 1,
                "r6b": c / c.shift(6) - 1, "vol30": vol30,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D"); A["hour"] = A["ts"].dt.hour; A["year"] = A["ts"].dt.year
    # coin means on own non-overlapping grids
    cms = {}
    for h, col in [(1, "f1"), (3, "f3"), (6, "f6"), (12, "f12")]:
        g = A[(A["pos"] % h == 0) & A[col].notna()]
        cms[col] = g.groupby("coin")[col].mean()
        A["x" + col] = A[col] - A["coin"].map(cms[col])

    def summ(d, col="xf3"):
        d = d[d[col].notna()]
        n = len(d)
        if n < 5:
            return pd.Series({"n": n, "mean%": np.nan, "t_day": np.nan, "days": 0})
        m = d[col].mean()
        dev = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan, "days": d["day"].nunique()})

    out = {}
    # all breakout bars (not only grid), keep first breakout bar of each 3-bar run to avoid double counting
    br = A[A["depth"] > 0].copy()
    br = br.sort_values(["coin", "win", "pos"])
    br["gap"] = br.groupby(["coin", "win"])["pos"].diff()
    brf = br[(br["gap"].isna()) | (br["gap"] >= 3)].copy()
    out["all-bar breakouts (spaced >=3 bars) by hour, 3bar"] = brf.groupby("hour").apply(summ).round(3)
    brf["dq"] = pd.qcut(brf["depth"], 3, labels=["d_lo", "d_mid", "d_hi"])
    brf["vq"] = pd.qcut(brf["vr"], 3, labels=["v_lo", "v_mid", "v_hi"])
    out["spaced breakouts depth x vol, 3bar"] = brf.groupby(["dq", "vq"]).apply(summ).round(3)
    brf["score"] = brf["depth"].rank(pct=True) * brf["vr"].rank(pct=True)
    brf["sq"] = pd.qcut(brf["score"], 5, labels=False)
    out["score quintile: horizons"] = pd.concat({
        k: brf.groupby("sq").apply(lambda d: summ(d, k))[["mean%", "t_day"]] for k in ["xf1", "xf3", "xf6", "xf12"]
    }, axis=1).round(3)
    corner = brf[(brf["dq"] == "d_hi") & (brf["vq"] == "v_hi")]
    out["corner by year, 3bar"] = corner.groupby("year").apply(summ).round(3)
    out["corner by coin, 3bar"] = corner.groupby("coin").apply(summ).round(3)
    out["corner by hour, 3bar"] = corner.groupby("hour").apply(summ).round(3)
    out["corner by regime, 3bar"] = corner.groupby(["trend", "agit"]).apply(summ).round(3)
    # raw (total) move in corner and others, for cost comparison
    out["corner total move % (f3,f6)"] = pd.Series({"f3": 100 * corner["f3"].mean(), "f6": 100 * corner["f6"].mean(),
                                                   "xf6": 100 * corner["xf6"].mean(), "n": len(corner)}).round(3)
    # hour 12 bar effect on all bars (non-breakout)
    nb = A[~(A["depth"] > 0) & (A["pos"] % 3 == 0)]
    out["non-breakout grid by hour, 3bar"] = nb.groupby("hour").apply(summ).round(3)
    # 24h reversal: spaced by 6, all bars, by regime, bottom and middle-high deciles
    g6 = A[(A["pos"] % 6 == 0) & A["xf6"].notna() & A["vol30"].notna()].copy()
    g6["z"] = g6["r6b"] / (g6["vol30"] * np.sqrt(6))
    g6["zq"] = pd.qcut(g6["z"], 5, labels=False)
    out["24h z quintile -> 6bar by trend"] = g6.groupby(["trend", "zq"]).apply(summ, "xf6")[["n", "mean%", "t_day"]].round(3)
    g6["year"] = g6["ts"].dt.year
    out["24h z bottom quintile by year"] = g6[g6["zq"] == 0].groupby("year").apply(summ, "xf6").round(3)
    return out
