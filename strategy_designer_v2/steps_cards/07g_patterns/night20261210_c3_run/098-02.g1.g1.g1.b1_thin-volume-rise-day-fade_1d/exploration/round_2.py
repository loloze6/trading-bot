import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            r1 = c.pct_change()
            b["r1"] = r1
            b["scaled"] = r1 / r1.abs().rolling(60, min_periods=20).mean().shift(1)
            rng = (h - l).replace(0, np.nan)
            b["cloc"] = (c - l) / rng
            b["vratio"] = v / v.rolling(20, min_periods=10).mean().shift(1)
            b["lvr"] = np.log(b["vratio"])
            b["f2"] = c.shift(-2) / c - 1
            b["f1"] = c.shift(-1) / c - 1
            b["f12"] = c.shift(-2) / c.shift(-1) - 1
            b["f5"] = c.shift(-5) / c - 1
            b["grid2"] = (np.arange(len(b)) % 2 == 0)
            b["grid5"] = (np.arange(len(b)) % 5 == 0)
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    g2 = B[B.grid2 & B.f2.notna()]; cm2 = g2.groupby("coin")["f2"].mean()
    g5 = B[B.grid5 & B.f5.notna()]; cm5 = g5.groupby("coin")["f5"].mean()
    B["ex2"] = -(B["f2"] - B["coin"].map(cm2))
    B["ex5"] = -(B["f5"] - B["coin"].map(cm5))
    def dayt(df, col):
        d = df.dropna(subset=[col]).groupby("day")[col].sum()
        n = df[col].notna().sum()
        m = df[col].mean()
        return pd.Series({"cases": n, "days": len(d), "mean": m,
                          "t_day": d.mean() / (d.std() / np.sqrt(len(d))) if len(d) > 2 else np.nan})
    R = B[B.rc & B.grid2 & B.ex2.notna() & B.vratio.notna()].copy()
    out = {}
    R["q_vr"] = pd.qcut(R["vratio"], 5, labels=False)
    out["vol quintile all rc days, day-t"] = R.groupby("q_vr").apply(lambda x: dayt(x, "ex2"))
    out["vratio quintile edges"] = R.groupby("q_vr")["vratio"].agg(["min", "max"])
    up = R[R.r1 > 0]; dn = R[R.r1 <= 0]
    out["vol quintile, up days"] = up.groupby("q_vr").apply(lambda x: dayt(x, "ex2"))
    out["vol quintile, down days"] = dn.groupby("q_vr").apply(lambda x: dayt(x, "ex2"))
    R["hi_close"] = R.cloc > 0.5
    out["vol quintile x high close"] = R.groupby(["hi_close", "q_vr"]).apply(lambda x: dayt(x, "ex2"))
    # correlation / slope of ex2 on log vratio
    x = R.lvr; y = R.ex2
    sl = np.polyfit(x, y, 1)[0]
    out["slope ex2 on log vratio, corr"] = pd.Series({"slope": sl, "corr": np.corrcoef(x, y)[0, 1], "n": len(R)})
    # day 1 vs day 2 split for thin-volume quintile
    th = R[R.q_vr == 0]
    out["thinnest q: raw f1, f12, f2 means"] = th[["f1", "f12", "f2"]].mean()
    # 5-day horizon by vol quintile (grid5)
    R5 = B[B.rc & B.grid5 & B.ex5.notna() & B.vratio.notna()].copy()
    R5["q_vr"] = pd.qcut(R5["vratio"], 5, labels=False)
    out["5d ex by vol quintile"] = R5.groupby("q_vr").apply(lambda x: dayt(x, "ex5"))
    # by year for thinnest quintile
    out["thinnest q by year"] = th.groupby(pd.to_datetime(th.timestamp).dt.year).apply(lambda x: dayt(x, "ex2"))
    out["thinnest q by coin"] = th.groupby("coin").apply(lambda x: dayt(x, "ex2"))
    # outside rc, same gradient? (all other regimes)
    O = B[(~B.rc) & B.grid2 & B.ex2.notna() & B.vratio.notna()].copy()
    O["q_vr"] = pd.qcut(O["vratio"], 5, labels=False)
    out["outside rc: vol quintile"] = O.groupby("q_vr").apply(lambda x: dayt(x, "ex2"))
    return out
