def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in df.columns]
            O = pd.concat([df[f"other_close_{k}"].astype(float) for k in oc], axis=1)
            orr = O / O.shift(3) - 1
            valid = orr.notna()
            fall = (orr < 0) & valid
            rise = (orr > 0) & valid
            n = valid.sum(axis=1)
            share_fall = fall.sum(axis=1) / n.replace(0, np.nan)
            mkt3 = orr.mean(axis=1)
            r3 = c / c.shift(3) - 1
            for h in [1, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                sub = pd.DataFrame({"coin": coin, "w": w, "h": h,
                                    "ts": df["timestamp"].values[idx],
                                    "r3": r3.values[idx], "sf": share_fall.values[idx],
                                    "mkt3": mkt3.values[idx], "nother": n.values[idx],
                                    "fwd": fwd.values[idx],
                                    "trend": df["regime_trend"].values[idx],
                                    "agit": df["regime_agitation"].values[idx]})
                rows.append(sub)
    A = pd.concat(rows).dropna(subset=["r3", "sf", "fwd"])
    A = A[A.nother >= 3]
    A["drift"] = A.groupby(["coin", "h"])["fwd"].transform("mean")
    A["u"] = A["fwd"] - A["drift"]
    A["yr"] = pd.to_datetime(A["ts"]).dt.year
    A["own"] = np.where(A.r3 < 0, "fall", "rise")
    A["br"] = pd.cut(A.sf, [-0.01, 0.25, 0.5, 0.75, 1.0], labels=["sf<=.25", ".25-.5", ".5-.75", ">.75"])

    def ct(g):
        x = g["u"]
        m = x.mean()
        d = (x - m).groupby(g["ts"]).sum()
        G = len(d)
        se = np.sqrt((d ** 2).sum() * G / max(G - 1, 1)) / len(x) if G > 1 else np.nan
        return pd.Series({"n": len(x), "days": G, "mean_u%": 100 * m, "t": m / se if se else np.nan})

    out = {}
    out["by_h_own_breadth (u signed: + = coin rises vs drift)"] = A.groupby(["h", "own", "br"]).apply(ct).round(3)
    L = A[(A.h == 5) & (A.r3 < 0) & (A.sf <= 0.5)].copy()
    out["lone_fall_h5_by_year"] = L.groupby("yr").apply(ct).round(3)
    out["lone_fall_h5_by_trend"] = L.groupby("trend").apply(ct).round(3)
    out["lone_fall_h5_by_agit"] = L.groupby("agit").apply(ct).round(3)
    L["depth"] = pd.qcut(L.r3, 3, labels=["deep", "mid", "shallow"])
    out["lone_fall_h5_by_depth"] = L.groupby("depth").apply(ct).round(3)
    out["lone_fall_h5_by_coin"] = L.groupby("coin").apply(ct).round(3)
    # relative move: own 3d minus others' mean 3d, terciles, all cases
    for h in [3, 5, 10]:
        B = A[A.h == h].copy()
        B["rel"] = B.r3 - B.mkt3
        B["relq"] = pd.qcut(B.rel, 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
        out[f"rel_quintile_h{h}"] = B.groupby("relq").apply(ct).round(3)
    return out
