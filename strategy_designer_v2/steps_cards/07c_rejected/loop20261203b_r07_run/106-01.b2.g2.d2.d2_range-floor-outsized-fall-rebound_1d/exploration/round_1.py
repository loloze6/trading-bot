def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift per horizon over all windows (non-overlapping grid)
        drift = {}
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20, min_periods=15).mean().shift(1)
            hi = b["high"].rolling(20, min_periods=10).max()
            lo = b["low"].rolling(20, min_periods=10).min()
            pos = (c - lo) / (hi - lo)
            ret5 = c.pct_change(5)
            n = len(b)
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(n) % h) == 0
                df = pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "year": pd.to_datetime(b["timestamp"]).dt.year,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                    "r1": r1, "z": r1 / mabs, "pos": pos, "ret5": ret5,
                    "fc": b["forecast"], "fwd": fwd, "un": fwd - drift[h],
                    "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                    "grid": grid})
                rows.append(df)
    D = pd.concat(rows)
    D = D[D["reg"] & D["grid"] & D["fwd"].notna()]

    def summ(g):
        x = g["un"].dropna()
        dd = g.groupby("day")["un"].sum()
        t = x.mean() / (dd.std(ddof=1) * np.sqrt(len(dd)) / len(x)) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(x), "mean_un%": 100 * x.mean(), "t_day": t, "mean_tot%": 100 * g["fwd"].mean()})

    out["all regime bars by h"] = D.groupby("h").apply(summ)
    D["dir"] = np.where(D["r1"] < 0, "down", "up")
    out["by h, day dir"] = D.groupby(["h", "dir"]).apply(summ)
    Dd = D.dropna(subset=["z"]).copy()
    Dd["zq"] = Dd.groupby("h")["z"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["by h, z quintile (0=biggest fall)"] = Dd.groupby(["h", "zq"]).apply(summ)
    Dp = D.dropna(subset=["pos"]).copy()
    Dp["pq"] = Dp.groupby("h")["pos"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["by h, dir, range pos quartile (0=low)"] = Dp.groupby(["h", "dir", "pq"]).apply(summ)
    Dr = D.dropna(subset=["ret5"]).copy()
    Dr["rq"] = Dr.groupby("h")["ret5"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["by h, 5d ret quartile (0=low)"] = Dr.groupby(["h", "rq"]).apply(summ)
    A = D[D["fc"] > 0]
    out["active bars by h"] = A.groupby("h").apply(summ)
    out["active h3 by coin"] = A[A.h == 3].groupby("coin").apply(summ)
    out["active h3 by year"] = A[A.h == 3].groupby("year").apply(summ)
    out["regime h3 by coin"] = D[D.h == 3].groupby("coin").apply(summ)
    return out
