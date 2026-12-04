def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["hi30"] = c.rolling(30).max()
            b["lo30"] = c.rolling(30).min()
            b["pos30"] = (c - b["lo30"]) / (b["hi30"] - b["lo30"])
            b["dd30"] = c / b["hi30"] - 1
            rng = (b["high"] - b["low"]).astype(float)
            b["clv"] = (c - b["low"]) / rng.replace(0, np.nan)
            b["range_rel"] = (rng / c) / (rng / c).rolling(20).mean()
            b["vol_rel"] = b["volume"] / b["volume"].rolling(20).mean()
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol_ratio"] = b["vol20"] / b["r1"].rolling(60).std()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["held"] = b["postRebalance_current_allocation"].astype(float)
            g = b.iloc[::H].copy()
            allret.append(g["fwd"].dropna())
            g["coin"] = coin; g["win"] = w
            g["day"] = pd.to_datetime(g["timestamp"]).dt.floor("D")
            frames.append(g)
        drift = pd.concat(allret).mean()
        for g in frames:
            g["ex"] = g["fwd"] - drift
            rows.append(g)
    d = pd.concat(rows)
    d = d[(d.regime_trend == "choppy") & (d.regime_agitation == "agitated")].dropna(subset=["ex"])
    out = {}
    out["n cases, days, mean ex, t"] = pd.Series({"n": len(d), "days": d.day.nunique(), "mean": d.ex.mean(),
        "t": d.ex.mean() / (d.ex.std() / np.sqrt(len(d)))})
    def dayt(s):
        x = s.ex - 0
        ds = x.groupby(s.day).sum()
        return x.mean() / (np.sqrt((ds ** 2).sum()) / len(x)) if len(x) > 2 else np.nan
    feats = ["r1", "r5", "r20", "pos30", "dd30", "clv", "range_rel", "vol_rel", "vol20", "vol_ratio", "forecast"]
    sp = {}
    qt = []
    for f in feats:
        s = d.dropna(subset=[f])
        rho, p = stats.spearmanr(s[f], s.ex)
        sp[f] = (rho, p, len(s))
        q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
        m = s.groupby(q).ex.mean()
        tt = s.groupby(q).apply(dayt)
        qt.append(pd.Series({**{f"q{i}m": m.get(i) for i in range(5)}, **{f"q{i}t": tt.get(i) for i in range(5)}}, name=f))
    out["spearman"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    out["quintiles mean ex / day-t"] = pd.DataFrame(qt)
    out["by weekday"] = d.groupby("wd").ex.agg(["mean", "count"])
    out["by coin"] = d.groupby("coin").ex.agg(["mean", "count"])
    out["by window"] = d.groupby("win").ex.agg(["mean", "count"])
    # book: daily returns in regime days
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b.close.astype(float)
            nxt = c.shift(-1) / c - 1
            m = (b.regime_trend == "choppy") & (b.regime_agitation == "agitated")
            al = b.postRebalance_current_allocation.astype(float)
            dd.append(pd.DataFrame({"pnl": (al * nxt)[m], "nxt": nxt[m], "held": (al > 0)[m], "r1": c.pct_change()[m]}))
    dd = pd.concat(dd).dropna()
    out["regime coin-days: next-day ret held vs not"] = dd.groupby("held").nxt.agg(["mean", "std", "count"])
    dd["r1q"] = pd.qcut(dd.r1, 5, labels=False)
    out["next-day ret by today's return quintile (all regime coin-days)"] = dd.groupby("r1q").nxt.agg(["mean", "count", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    return out
