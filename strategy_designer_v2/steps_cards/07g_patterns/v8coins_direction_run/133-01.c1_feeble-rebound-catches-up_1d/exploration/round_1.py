def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd.shift(1)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "r1": r1, "z": z, "sd": sd,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            for h in (2, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            # fall two days ago and recovered share
            zf = z.shift(2)
            fall_close = c.shift(2); pre = c.shift(3)
            df["zfall2"] = zf
            df["rec"] = (c - fall_close) / (pre - fall_close)
            df["r5past"] = c / c.shift(5) - 1
            df["r20past"] = c / c.shift(20) - 1
            df["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            df["alloc"] = b["postRebalance_current_allocation"].values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
    out = {}
    # drift per coin over 10 days non-overlapping grid
    g10 = d[d["pos"] % 10 == 0].dropna(subset=["f10"])
    drift = g10.groupby("coin")["f10"].mean()
    usual = g10.groupby("coin")["f10"].std()
    d["x10"] = d["f10"] - d["coin"].map(drift)
    d["s10"] = d["x10"] / d["coin"].map(usual)
    def tt(s):
        s = s.dropna()
        if len(s) < 3: return (len(s), np.nan, np.nan)
        return (len(s), s.mean(), s.mean() / (s.std() / np.sqrt(len(s))))
    # 1. regime grid (non-overlap 10 day)
    g = d[d["pos"] % 10 == 0]
    out["10d excess by regime (grid)"] = g.groupby("reg")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    # 2. after sharp falls (z<=-2) by regime, cases thinned: first per 10 days
    def thin(sub):
        keep = []; last = {}
        for i, r in sub.sort_values(["coin", "win", "pos"]).iterrows():
            k = (r.coin, r.win)
            if k in last and r.pos - last[k] < 10: continue
            last[k] = r.pos; keep.append(i)
        return sub.loc[keep]
    fall = thin(d[(d["z"] <= -2)])
    out["after z<=-2 fall day: 10d excess by regime"] = fall.groupby("reg")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    up = thin(d[(d["z"] >= 2)])
    out["after z>=2 up day: 10d excess by regime"] = up.groupby("reg")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    # 3. two days after a fall: by recovered share, all regimes
    pf = thin(d[d["zfall2"] <= -2].dropna(subset=["rec"]))
    pf["recq"] = pd.cut(pf["rec"], [-10, 0, 0.5, 1, 10], labels=["<0", "0-.5", ".5-1", ">1"])
    out["2d after fall, by recovered share (all regimes)"] = pf.groupby("recq")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    out["2d after fall, by share, rising agitated only"] = pf[pf.reg == "rising agitated"].groupby("recq")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    out["corr rec vs x10 by trend"] = pf.groupby("trend").apply(lambda s: pd.Series({"n": len(s.dropna(subset=["x10"])), "spearman": stats.spearmanr(s["rec"], s["x10"], nan_policy="omit")[0]}))
    # 4. past 20d return quintile vs future, by regime (grid)
    g = d[d["pos"] % 10 == 0].dropna(subset=["x10", "r20past"]).copy()
    g["q"] = g.groupby("coin")["r20past"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["grid: past 20d quintile -> 10d excess"] = g.groupby("q")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    out["grid: past20 quintile x trend mean x10"] = g.groupby(["trend", "q"])["x10"].mean().unstack()
    # 5. weekday daily returns
    out["daily return by weekday"] = d.groupby("wd")["r1"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    # vol level
    d["volq"] = d.groupby("coin")["sd"].transform(lambda s: pd.qcut(s.rank(method="first"), 4, labels=False))
    g = d[d["pos"] % 10 == 0]
    out["grid: 20d vol quartile -> 10d excess"] = g.groupby("volq")["x10"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    out["coin windows/rows"] = d.groupby("coin").size()
    return out
