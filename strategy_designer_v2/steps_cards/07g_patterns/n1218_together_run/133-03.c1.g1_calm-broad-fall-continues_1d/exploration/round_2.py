def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def tday(df, col):
        n = len(df)
        if n < 2:
            return pd.Series({"n": n, "days": df.ts.nunique(), "mean": np.nan, "t": np.nan})
        m = df[col].mean()
        d = df.groupby("ts")[col].apply(lambda x: (x - m).sum())
        se = np.sqrt((d ** 2).sum()) / n
        return pd.Series({"n": n, "days": df.ts.nunique(), "mean": m, "t": m / se if se else np.nan})
    # Panel from LTC's record: LTC + 11 others, all windows
    rows = []
    for w, b in data["bars"]["LTCUSD"].items():
        b = b.reset_index(drop=True)
        cols = ["close"] + [f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]
        P = b[cols].astype(float)
        R3 = P / P.shift(3) - 1
        F5 = P.shift(-5) / P - 1
        idx = np.arange(len(b))
        for j, cj in enumerate(cols):
            oth = R3.drop(columns=[cj])
            nav = oth.notna().sum(axis=1)
            up = (oth > 0).sum(axis=1) / nav.replace(0, np.nan)
            dn = (oth < 0).sum(axis=1) / nav.replace(0, np.nan)
            m3 = oth.mean(axis=1)
            df = pd.DataFrame({"coin": cj, "w": w, "ts": b["timestamp"].values, "r3": R3[cj], "up": up, "dn": dn,
                               "m3": m3, "nav": nav, "f5": F5[cj], "pi": idx})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A = A[(A.pi % 5 == 0) & (A.nav >= 3)].dropna(subset=["r3", "f5", "m3"])
    A = A[A.r3 != 0]
    mu = A.groupby("coin")["f5"].mean(); sd = A.groupby("coin")["f5"].std()
    A["ex5"] = A.f5 - A.coin.map(mu)
    A["s"] = np.sign(A.r3)
    A["with"] = np.where(A.s > 0, A.up, A.dn)
    A["sx"] = A.s * A.ex5
    A["sxn"] = A.sx / A.coin.map(sd)
    A["dir"] = np.where(A.s > 0, "up", "down")
    A["breadth"] = pd.cut(A["with"], [-0.01, 0.35, 0.65, 1.01], labels=["lone", "split", "broad"])
    out["panel_cont_dir_breadth"] = A.groupby(["dir", "breadth"]).apply(lambda d: tday(d, "sx")).round(4)
    # size-matched: large own moves only (|r3| above coin median)
    med = A.groupby("coin")["r3"].apply(lambda x: x.abs().median())
    L = A[A.r3.abs() > A.coin.map(med)]
    out["panel_cont_large_moves"] = L.groupby(["dir", "breadth"]).apply(lambda d: tday(d, "sx")).round(4)
    # graded: slope of sxn on 'with' by direction, day-clustered
    def slope(df):
        x = df["with"].values; y = df["sxn"].values
        xc = x - x.mean(); b = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
        e = y - y.mean() - b * xc
        g = pd.DataFrame({"ts": df.ts.values, "u": xc * e}).groupby("ts")["u"].sum()
        se = np.sqrt((g ** 2).sum()) / (xc ** 2).sum()
        return pd.Series({"n": len(df), "slope": b, "t": b / se})
    out["panel_slope_by_dir"] = A.groupby("dir").apply(slope).round(4)
    A["yr"] = pd.to_datetime(A.ts).dt.year
    out["panel_lone_down_by_year"] = A[(A.dir == "down") & (A.breadth == "lone")].groupby("yr").apply(lambda d: tday(d, "sx")).round(4)
    out["panel_lone_by_coin"] = A[A.breadth == "lone"].groupby("coin").apply(lambda d: tday(d, "sx")).round(4)
    # relative move: own r3 minus others' mean, quintiles, signed continuation of the relative move
    A["rel"] = A.r3 - A.m3
    A["rq"] = A.groupby("yr")["rel"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["panel_ex5_by_rel_quintile"] = A.groupby("rq").apply(lambda d: pd.concat([tday(d, "ex5"), pd.Series({"rel": d.rel.mean()})])).round(4)
    # recorded coins with regime: agitated broad/split continuation, graded
    R = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b.close.astype(float)
            O = b[[x for x in b.columns if x.startswith("other_close_")]].astype(float)
            r3 = c / c.shift(3) - 1; o3 = O / O.shift(3) - 1
            nav = o3.notna().sum(axis=1)
            R.append(pd.DataFrame({"coin": coin, "ts": b.timestamp.values, "r3": r3,
                                   "up": (o3 > 0).sum(axis=1) / nav.replace(0, np.nan),
                                   "dn": (o3 < 0).sum(axis=1) / nav.replace(0, np.nan), "nav": nav,
                                   "f5": c.shift(-5) / c - 1, "agit": b.regime_agitation.values,
                                   "trend": b.regime_trend.values, "pi": np.arange(len(b))}))
    R = pd.concat(R, ignore_index=True)
    R = R[(R.pi % 5 == 0) & (R.nav >= 3)].dropna(subset=["r3", "f5"])
    R = R[R.r3 != 0]
    R["ex5"] = R.f5 - R.coin.map(R.groupby("coin").f5.mean())
    R["s"] = np.sign(R.r3); R["with"] = np.where(R.s > 0, R.up, R.dn)
    R["sx"] = R.s * R.ex5; R["sxn"] = R.sx / R.coin.map(R.groupby("coin").f5.std())
    R["dir"] = np.where(R.s > 0, "up", "down")
    out["rec_slope_by_agit"] = R[R.agit != "unknown"].groupby("agit").apply(slope).round(4)
    out["rec_slope_by_trend"] = R[R.trend != "unknown"].groupby("trend").apply(slope).round(4)
    out["rec_cont_agit_with_gt_half"] = R[(R.agit != "unknown") & (R["with"] > 0.5)].groupby(["agit", "dir"]).apply(lambda d: tday(d, "sx")).round(4)
    return out
