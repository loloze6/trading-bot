def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos_in_win": np.arange(len(b)),
                "z1": r1 / sd20, "r1": r1, "sd20": sd20,
                "r4": c / c.shift(4) - 1, "z4": (c / c.shift(4) - 1) / (sd20 * 2),
                "wd": ts.dt.weekday, "dkey": ts.dt.floor("D").astype("int64"),
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1, "n3": c.shift(-3) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "pos": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for k in ["n1", "n2", "n3"]:
        d[k + "x"] = d[k] - d["coin"].map(d.groupby("coin")[k].mean())
    fa = d[d.fa].copy()
    out = {}
    def tday(s, k):
        g = s.groupby("dkey")[k].sum()
        return pd.Series({"mean": s[k].mean(), "n": len(s), "days": len(g),
                          "t_day": g.mean() / g.std() * np.sqrt(len(g)) if len(g) > 2 else np.nan})
    # Friday and Saturday, day-clustered
    out["Fri n1x FA"] = tday(fa[fa.wd == 4].dropna(subset=["n1x"]), "n1x")
    out["Sat n1x FA"] = tday(fa[fa.wd == 5].dropna(subset=["n1x"]), "n1x")
    out["Fri n1x not FA"] = tday(d[(~d.fa) & (d.wd == 4)].dropna(subset=["n1x"]), "n1x")
    out["Sat n1x not FA"] = tday(d[(~d.fa) & (d.wd == 5)].dropna(subset=["n1x"]), "n1x")
    # Friday graded by week-to-date return (Mon-Thu, close Thu -> Fri decision uses r4 at Fri close)
    fr = fa[fa.wd == 4].dropna(subset=["z4", "n1x"])
    rho, p = stats.spearmanr(fr.z4, fr.n1x)
    q = pd.qcut(fr.z4.rank(method="first"), 3, labels=False)
    out["Fri graded by 4d return"] = fr.groupby(q)[["z4", "n1x"]].mean().assign(n=fr.groupby(q).size(), rho=rho, p=p)
    fr1 = fa[fa.wd == 4].dropna(subset=["z1", "n1x"])
    rho, p = stats.spearmanr(fr1.z1, fr1.n1x)
    out["Fri graded by z1 rho,p"] = pd.Series({"rho": rho, "p": p, "n": len(fr1)})
    # down-day falls, non-overlapping 2-day grid, day-clustered
    for k, step in [("n1x", 1), ("n2x", 2), ("n3x", 3)]:
        s = fa[(fa.pos_in_win % step == 0) & (fa.z1 < 0)].dropna(subset=["z1", k]).copy()
        s["sev"] = -s.z1
        rho, p = stats.spearmanr(s.sev, s[k])
        s["w"] = s[k] * s.sev
        g = s.groupby("dkey")["w"].sum()
        top = s[s.sev >= s.sev.quantile(0.75)]
        out[f"down days graded {k}"] = pd.Series({"n": len(s), "rho": rho, "p": p,
            "weighted t_day": g.mean() / g.std() * np.sqrt(len(g)),
            "top quarter mean": top[k].mean(), "top n": len(top),
            "top quarter t_day": tday(top, k)["t_day"]})
    # top-quarter falls by window
    s = fa[(fa.z1 < 0)].dropna(subset=["z1", "n2x"])
    top = s[-s.z1 >= (-s.z1).quantile(0.75)]
    out["big falls n2x by window"] = top.groupby("win")["n2x"].agg(["mean", "count"])
    return out
