def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l)
            mr = rng.rolling(30, min_periods=20).mean()
            b["r1"] = c.pct_change()
            b["fall_r"] = (-(c - c.shift(1))).clip(lower=0) / mr
            b["move_r"] = (c - c.shift(1)) / mr
            b["clv"] = (c - l) / rng.replace(0, np.nan)
            b["wid"] = rng / mr
            b["ret3"] = c / c.shift(3) - 1
            b["ret5"] = c / c.shift(5) - 1
            b["ret10"] = c / c.shift(10) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["dd60"] = c / c.rolling(60, min_periods=30).max() - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol_ratio"] = b["vol20"] / b["r1"].rolling(90, min_periods=60).std()
            for hz in (1, 2, 3, 5, 10):
                b[f"f{hz}"] = c.shift(-hz) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = b["ts"].dt.weekday; b["yr"] = b["ts"].dt.year
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean drift per horizon over all windows (grid)
    drift = {}
    for hz in (1, 2, 3, 5, 10):
        g = B[B["pos"] % hz == 0]
        drift[hz] = g.groupby("coin")[f"f{hz}"].mean()
    for hz in (1, 2, 3, 5, 10):
        B[f"x{hz}"] = B[f"f{hz}"] - B["coin"].map(drift[hz])
    F = B[B["fa"]].copy()
    out = {}
    out["fa share / n bars"] = pd.Series({"n_fa": len(F), "share": B["fa"].mean()})
    def tstat(s):
        s = s.dropna()
        if len(s) < 5: return (len(s), np.nan, np.nan)
        return (len(s), s.mean(), s.mean() / (s.std() / np.sqrt(len(s))))
    def qtab(var, hz, q=5):
        G = F[F["pos"] % hz == 0].dropna(subset=[var, f"x{hz}"])
        G = G.assign(qq=pd.qcut(G[var].rank(method="first"), q, labels=False))
        r = G.groupby("qq").agg(n=(f"x{hz}", "size"), lo=(var, "min"), hi=(var, "max"),
                                mx=(f"x{hz}", "mean"), mf=(f"f{hz}", "mean"))
        r["t"] = G.groupby("qq")[f"x{hz}"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
        sp = stats.spearmanr(G[var], G[f"x{hz}"])
        r.loc["spearman", "mx"] = sp.correlation; r.loc["spearman", "t"] = sp.pvalue
        return r
    for var in ["move_r", "clv", "wid", "ret5", "ret20", "dd60", "vol_ratio"]:
        for hz in (1, 5, 10):
            out[f"{var} h{hz}"] = qtab(var, hz)
    # mean excess by horizon in FA
    out["fa mean excess by hz"] = pd.DataFrame({hz: tstat(F[F["pos"] % hz == 0][f"x{hz}"]) for hz in (1,2,3,5,10)}, index=["n","mean","t"]).T
    out["fa weekday x1"] = F.groupby("wd")["x1"].agg(["size", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    out["fa year x5"] = F[F["pos"] % 5 == 0].groupby("yr")["x5"].agg(["size", "mean"])
    out["fa coin x5"] = F[F["pos"] % 5 == 0].groupby("coin")["x5"].agg(["size", "mean"])
    return out
