def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r0": r, "z": r / sd, "nxt": c.shift(-1) / c - 1,
                "nxt3": c.shift(-3) / c - 1, "pos": np.arange(len(b)),
                "vol": b["volume"].astype(float),
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float)})
            df["vrel"] = np.log(df["vol"] / df["vol"].rolling(28).median())
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["nxt"].mean()
    mu3 = d[d.pos % 3 == 0].groupby("coin")["nxt3"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(mu)
    d["ex3"] = d["nxt3"] - d["coin"].map(mu3)
    d["day"] = d["ts"].dt.floor("D")
    d["reg"] = d["tr"].astype(str) + " " + d["ag"].astype(str)

    def tclust(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        n = len(s)
        if n < 10: return (np.nan, np.nan, n)
        m = s[col].mean()
        se = np.sqrt(((g - g * 0) ** 2).sum() - 0) if False else None
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return (m, m / se if se > 0 else np.nan, n)

    out = {}
    # 1 next-day excess by z bucket, all regimes
    d["zb"] = pd.cut(d["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    t = d.groupby("zb", observed=True).apply(lambda s: pd.Series(tclust(s, "ex"), index=["mean", "t", "n"]))
    out["nextday_ex_by_z_all"] = t
    # 2 by regime, falls z<-1 vs rises z>1
    res = []
    for reg, s in d.groupby("reg"):
        for lab, m in [("fall z<-1", s.z < -1), ("rise z>1", s.z > 1), ("all", s.z.notna())]:
            mm, tt, n = tclust(s[m], "ex")
            res.append([reg, lab, mm, tt, n])
    out["by_regime"] = pd.DataFrame(res, columns=["reg", "case", "mean", "t", "n"])
    # 3 day-3 grid, by regime, falls
    g3 = d[d.pos % 3 == 0]
    res = []
    for reg, s in g3.groupby("reg"):
        for lab, m in [("fall z<-1", s.z < -1), ("rise z>1", s.z > 1)]:
            mm, tt, n = tclust(s[m], "ex3")
            res.append([reg, lab, mm, tt, n])
    out["by_regime_3d"] = pd.DataFrame(res, columns=["reg", "case", "mean", "t", "n"])
    # 4 turn of month
    dom = d["ts"].dt.day
    last = (d["ts"] + pd.Timedelta(days=1)).dt.month != d["ts"].dt.month
    tom = np.where(last, "last", np.where(dom <= 3, "first3", np.where(dom <= 10, "d4-10", "other")))
    d["tom"] = tom
    d["r0ex"] = d["r0"] - d["coin"].map(d.groupby("coin")["r0"].mean())
    res = []
    for k, s in d.groupby("tom"):
        mm, tt, n = tclust(s, "r0ex")
        res.append([k, mm, tt, n, s["vrel"].mean()])
    out["turn_of_month_sameday"] = pd.DataFrame(res, columns=["tom", "mean", "t", "n", "logvol_rel"])
    # 5 weekday same-day return
    d["wd"] = d["ts"].dt.weekday
    res = []
    for k, s in d.groupby("wd"):
        mm, tt, n = tclust(s, "r0ex")
        res.append([k, mm, tt, n])
    out["weekday_sameday"] = pd.DataFrame(res, columns=["wd", "mean", "t", "n"])
    # 6 volume after falls in rising: high vol vs low vol falls
    s = d[(d.tr == "rising") & (d.z < -1)]
    med = s["vrel"].median()
    out["rising_fall_hi_vol"] = str(tclust(s[s.vrel > med], "ex"))
    out["rising_fall_lo_vol"] = str(tclust(s[s.vrel <= med], "ex"))
    # 7 rising, by agitation, forecast-graded
    res = []
    for ag, s in d[(d.tr == "rising") & (d.z < 0)].groupby("ag"):
        q = pd.qcut(s["z"], 3, labels=["deep", "mid", "shallow"])
        for k, ss in s.groupby(q, observed=True):
            mm, tt, n = tclust(ss, "ex")
            res.append([ag, k, mm, tt, n])
    out["rising_fall_terciles_by_ag"] = pd.DataFrame(res, columns=["ag", "tercile", "mean", "t", "n"])
    # 8 by year in rising falls z<-1
    s = d[(d.tr == "rising") & (d.z < -1)]
    res = []
    for y, ss in s.groupby(s.ts.dt.year):
        mm, tt, n = tclust(ss, "ex")
        res.append([y, mm, tt, n])
    out["rising_fall_by_year"] = pd.DataFrame(res, columns=["year", "mean", "t", "n"])
    return out
