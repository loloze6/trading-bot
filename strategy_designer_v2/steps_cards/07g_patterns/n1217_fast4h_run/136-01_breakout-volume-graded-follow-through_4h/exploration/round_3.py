def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        drifts = {}
        sds = {}
        for h in (3, 6):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            drifts[h] = np.mean(rs); sds[h] = np.std(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; v = b["volume"]
            prevhi = hi.shift(1).rolling(6).max()
            lv = np.log(v / v.shift(1).rolling(30).mean())
            atr = (hi - lo).shift(1).rolling(30).mean()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "window": w, "pos": np.arange(len(b)),
                "up": (c > prevhi).values, "lv": lv.values,
                "dep": ((c - prevhi) / atr).values,
                "day": ts.dt.floor("D").values,
                "trend": b["regime_trend"].astype(str).values,
                "agit": b["regime_agitation"].astype(str).values})
            for h in (3, 6):
                df[f"x{h}"] = (c.shift(-h) / c - 1).values - drifts[h]
                df[f"s{h}"] = sds[h]
            rows.append(df)
    A = pd.concat(rows, ignore_index=True).dropna(subset=["lv", "dep"])

    def thin(d, h=3):
        keep = []
        for (cn, w), g in d.groupby(["coin", "window"]):
            last = -10**9
            for i, p in zip(g.index, g["pos"]):
                if p - last >= h:
                    keep.append(i); last = p
        return d.loc[keep]

    def ct(d, col):
        d = d.dropna(subset=[col])
        m = d[col].mean()
        s = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(d)
        return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean_%": round(m * 100, 3), "t_day": round(m / se, 2)})

    U = thin(A[A.up]).copy()
    out = {}
    # pooled slopes by trend
    sl = {}
    for tr, g in U.groupby("trend"):
        for h in (3, 6):
            gg = g.dropna(subset=[f"x{h}"])
            r = stats.linregress(gg["lv"], gg[f"x{h}"])
            sl[f"{tr} h{h}"] = {"n": len(gg), "slope_%": r.slope * 100, "t": r.slope / r.stderr}
    out["up break slope on lv by trend"] = pd.DataFrame(sl).T.round(3)
    # combined signal: lv * depth (in ATR)
    U["comb"] = U["lv"].clip(lower=0) * U["dep"]
    U["cq"] = pd.qcut(U["comb"].rank(method="first"), 5, labels=False)
    out["up break x3 by quintile of heavy*depth"] = U.groupby("cq").apply(lambda g: ct(g, "x3"))
    out["up break x6 by quintile of heavy*depth"] = U.groupby("cq").apply(lambda g: ct(g, "x6"))
    top = U[U.cq == 4]
    out["top quintile x3 by trend"] = top.groupby("trend").apply(lambda g: ct(g, "x3"))
    out["top quintile x3 by window: share>0"] = pd.Series({
        "windows": top.groupby("window")["x3"].mean().count(),
        "share_pos": (top.groupby("window")["x3"].mean() > 0).mean(),
        "share_pos_rising": (top[top.trend == "rising"].groupby("window")["x3"].mean() > 0).mean()})
    # size in rising trend, heavy third, slope of x3 on lv; strength
    R = U[U.trend == "rising"].dropna(subset=["x3"])
    R["lv3"] = pd.qcut(R["lv"], 3, labels=["light", "mid", "heavy"])
    out["rising x3 by vol third"] = R.groupby("lv3", observed=True).apply(lambda g: ct(g, "x3"))
    out["rising heavy strength x3"] = (R[R.lv3 == "heavy"]["x3"] / R[R.lv3 == "heavy"]["s3"]).mean()
    C = U[U.trend == "choppy"].dropna(subset=["x3"])
    C["lv3"] = pd.qcut(C["lv"], 3, labels=["light", "mid", "heavy"])
    out["choppy x3 by vol third"] = C.groupby("lv3", observed=True).apply(lambda g: ct(g, "x3"))
    return out
