def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; tc = b["trade_count"].astype(float); vol = b["volume"].astype(float)
            ats = vol / tc.replace(0, np.nan)
            b["tcr"] = tc / tc.shift(1).rolling(30, min_periods=20).mean() - 1
            ats3 = vol.rolling(3).sum() / tc.rolling(3).sum()
            b["atsr"] = ats3 / ats.shift(3).rolling(30, min_periods=20).mean() - 1
            b["mv3"] = c / c.shift(3) - 1
            b["r1"] = c / c.shift(1) - 1
            b["r1n"] = c.shift(-1) / c - 1
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd3"] = c.shift(-3) / c - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            rows.append(b[["coin","win","pos","day","wd","forecast","tcr","atsr","mv3","r1","r1n","fwd","fwd3",
                           "regime_trend","regime_agitation","postRebalance_current_allocation"]])
    df = pd.concat(rows, ignore_index=True)
    drift = df[df.pos % H == 0].groupby("coin")["fwd"].mean()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    def tday(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return pd.Series({"n": len(s), "days": s.day.nunique(), "mean": np.nan, "t": np.nan})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s.day.nunique(), "mean": m, "t": m / se})
    out = {}
    g = df[(df.pos % H == 0) & df.fwd.notna()].dropna(subset=["tcr","atsr","mv3"]).copy()
    g["crowd"] = (g.tcr > 0) & (g.atsr < 0)
    g["up"] = g.mv3 > 0
    g["rising"] = g.regime_trend.eq("rising")
    out["raw excess: crowd x up"] = g.groupby(["crowd","up"]).apply(lambda s: tday(s, "ex")).unstack(level=-1) if False else g.groupby(["crowd","up"]).apply(lambda s: tday(s, "ex"))
    out["raw excess: crowd x up x rising"] = g.groupby(["crowd","up","rising"]).apply(lambda s: tday(s, "ex"))
    cu = g[g.crowd & g.up].copy()
    cu["score"] = cu.tcr.rank(pct=True) + (-cu.atsr).rank(pct=True)
    cu["sq"] = pd.qcut(cu.score, 3, labels=False)
    out["crowd up: raw excess by score tercile"] = cu.groupby("sq").apply(lambda s: tday(s, "ex"))
    cu["mq"] = pd.qcut(cu.mv3, 3, labels=False)
    out["crowd up: raw excess by mv3 tercile"] = cu.groupby("mq").apply(lambda s: tday(s, "ex"))
    out["crowd up: by coin"] = cu.groupby("coin").apply(lambda s: tday(s, "ex"))
    # up moves all bars: tcr tercile
    up = g[g.up].copy()
    up["tq"] = pd.qcut(up.tcr, 3, labels=False)
    up["aq"] = pd.qcut(up.atsr, 3, labels=False)
    out["up moves: raw excess by tcr tercile x ats tercile (mean)"] = up.groupby(["tq","aq"])["ex"].mean().unstack()
    out["up moves: n by tcr x ats"] = up.groupby(["tq","aq"])["ex"].size().unstack()
    out["up moves: by ats tercile"] = up.groupby("aq").apply(lambda s: tday(s, "ex"))
    # coin next-day return by weekday, all coin-days
    a = df.dropna(subset=["r1n"])
    out["coin next-day return by weekday of decision bar"] = a.groupby("wd").apply(lambda s: tday(s, "r1n"))
    a2 = a.copy(); a2["pr"] = a2["postRebalance_current_allocation"] * a2["r1n"]
    out["position gain by weekday"] = a2.groupby("wd").apply(lambda s: tday(s, "pr"))
    return out
