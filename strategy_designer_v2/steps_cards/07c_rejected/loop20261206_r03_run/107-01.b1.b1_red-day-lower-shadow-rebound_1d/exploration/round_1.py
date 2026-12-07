def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            o, h, l, c = b.open, b.high, b.low, b.close
            rng = h - l
            base = rng.rolling(20, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b.timestamp).dt.floor("D"),
                "year": pd.to_datetime(b.timestamp).dt.year,
                "red": (c < o).values,
                "lw": ((np.minimum(o, c) - l) / base).values,
                "uw": ((h - np.maximum(o, c)) / base).values,
                "clv": ((c - l) / rng.replace(0, np.nan)).values,
                "dret": (c / c.shift(1) - 1).values,
                "rngr": (rng / base).values,
                "ra": ((b.regime_trend == "rising") & (b.regime_agitation == "agitated")).values,
            })
            for H in (1, 3, 5, 10):
                df[f"f{H}"] = (c.shift(-H) / c - 1).values
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon on grid over all windows
    drift = {}
    for H in (1, 3, 5, 10):
        g = A[A.pos % H == 0]
        drift[H] = g.groupby("coin")[f"f{H}"].mean()

    def meas(sub, H):
        g = sub[(sub.pos % H == 0)].dropna(subset=[f"f{H}"])
        if len(g) < 5:
            return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan, "days": 0})
        x = g[f"f{H}"] - g.coin.map(drift[H])
        m = x.mean()
        S = (x - m).groupby(g.day.values).sum()
        se = np.sqrt((S ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * m, "t": m / se, "days": S.size,
                          "raw%": 100 * g[f"f{H}"].mean()})

    R = A[A.ra].dropna(subset=["lw"])
    R = R.assign(lwq=pd.qcut(R.lw.rank(method="first"), 3, labels=["lo", "mid", "hi"]))
    res = {}
    for H in (1, 3, 5, 10):
        res[(H, "all RA")] = meas(R, H)
        for col in ["red", "green"]:
            s = R[R.red] if col == "red" else R[~R.red]
            for q in ["lo", "mid", "hi"]:
                res[(H, f"{col} lw {q}")] = meas(s[s.lwq == q], H)
    out["by horizon, color, shadow tercile"] = pd.DataFrame(res).T.round(3)
    # spearman of lw vs excess per horizon (grid), red and all
    sp = {}
    for H in (1, 3, 5, 10):
        g = R[R.pos % H == 0].dropna(subset=[f"f{H}"])
        x = g[f"f{H}"] - g.coin.map(drift[H])
        for nm, msk in [("red", g.red), ("all", g.red | ~g.red)]:
            for f in ["lw", "uw", "clv", "dret", "rngr"]:
                r, p = stats.spearmanr(g.loc[msk, f], x[msk], nan_policy="omit")
                sp[(H, nm, f)] = r
    out["spearman feature vs excess (RA)"] = pd.Series(sp).unstack().round(3)
    # by coin, red hi lw, H=3 ; and all RA H=3
    bc = {}
    for coin in R.coin.unique():
        s = R[R.coin == coin]
        bc[(coin, "red hi")] = meas(s[s.red & (s.lwq == "hi")], 3)
        bc[(coin, "all")] = meas(s, 3)
    out["by coin H3"] = pd.DataFrame(bc).T.round(3)
    by = {}
    for y in sorted(R.year.unique()):
        s = R[R.year == y]
        by[(y, "red hi")] = meas(s[s.red & (s.lwq == "hi")], 3)
        by[(y, "all")] = meas(s, 3)
    out["by year H3"] = pd.DataFrame(by).T.round(3)
    # close location tercile within RA, all days
    R2 = R.assign(cq=pd.qcut(R.clv.rank(method="first"), 3, labels=["low close", "mid", "high close"]),
                  dq=pd.qcut(R.dret.rank(method="first"), 3, labels=["down", "mid", "up"]))
    cl = {}
    for H in (1, 3, 5, 10):
        for q in ["low close", "mid", "high close"]:
            cl[(H, q)] = meas(R2[R2.cq == q], H)
        for q in ["down", "mid", "up"]:
            cl[(H, "day " + q)] = meas(R2[R2.dq == q], H)
    out["close location & day return terciles RA"] = pd.DataFrame(cl).T.round(3)
    return out
