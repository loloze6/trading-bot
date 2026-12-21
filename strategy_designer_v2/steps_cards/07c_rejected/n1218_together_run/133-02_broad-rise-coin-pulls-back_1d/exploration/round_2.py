def explore(data):
    import numpy as np, pandas as pd

    def ct(df, col="u"):
        d = df.dropna(subset=[col])
        n = len(d)
        if n < 5:
            return pd.Series({"n": n, "mean_pct": np.nan, "t": np.nan, "days": 0})
        m = d[col].mean()
        S = (d[col] - m).groupby(d["ts"]).sum()
        G = len(S)
        se = np.sqrt((S ** 2).sum() * G / max(G - 1, 1)) / n
        return pd.Series({"n": n, "mean_pct": 100 * m, "t": m / se if se > 0 else np.nan, "days": G})

    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [x for x in b.columns if x.startswith("other_close_")]
            O = b[oc].astype(float)
            r3 = c / c.shift(3) - 1
            Or3 = O / O.shift(3) - 1
            nv = Or3.notna().sum(axis=1).replace(0, np.nan)
            share = (Or3 > 0).sum(axis=1) / nv
            year = pd.to_datetime(b["timestamp"]).dt.year
            sd60 = (c / c.shift(1) - 1).rolling(60, min_periods=20).std()
            for h in [2, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "ts": b["timestamp"].values,
                                  "r3": r3.values, "share": share.values, "sd": sd60.values,
                                  "fwd": fwd.values, "trend": b["regime_trend"].values,
                                  "agit": b["regime_agitation"].values, "year": year.values}).iloc[idx]
                recs.append(d)
    A = pd.concat(recs, ignore_index=True).dropna(subset=["fwd"])
    A["drift"] = A.groupby(["coin", "h"])["fwd"].transform("mean")
    A["u"] = A["fwd"] - A["drift"]
    A = A.dropna(subset=["r3", "share"])
    out = {}

    # broad falls: coin down, most others down; long-direction unusual move
    BF = A[(A["r3"] < 0) & (A["share"] < 0.5)].copy()
    out["broadfall_by_h"] = BF.groupby("h").apply(ct)
    B5 = BF[BF["h"] == 5].copy()
    B5["z"] = B5["r3"] / (B5["sd"] * np.sqrt(3))
    B5["zq"] = pd.qcut(B5["z"], 4, labels=False, duplicates="drop")
    out["broadfall_h5_by_zfall_quartile(0=deepest)"] = B5.groupby("zq").apply(ct)
    B5["sb"] = pd.cut(B5["share"], [-0.01, 0.1, 0.25, 0.5], labels=["0-10", "10-25", "25-50"])
    out["broadfall_h5_by_upshare"] = B5.groupby("sb", observed=True).apply(ct)
    out["broadfall_h5_by_trend"] = B5.groupby("trend").apply(ct)
    out["broadfall_h5_by_agit"] = B5.groupby("agit").apply(ct)
    out["broadfall_h5_by_year"] = B5.groupby("year").apply(ct)
    out["broadfall_h5_by_coin"] = B5.groupby("coin").apply(ct)
    # lone falls: coin down, most others up
    LF = A[(A["r3"] < 0) & (A["share"] > 0.5)]
    out["lonefall_by_h"] = LF.groupby("h").apply(ct)
    # broad rise in choppy, graded
    BR = A[(A["r3"] > 0) & (A["share"] > 0.5) & (A["trend"] == "choppy")].copy()
    out["broadrise_choppy_by_h"] = BR.groupby("h").apply(ct)
    R5 = BR[BR["h"] == 5].copy()
    R5["z"] = R5["r3"] / (R5["sd"] * np.sqrt(3))
    R5["zq"] = pd.qcut(R5["z"], 2, labels=False, duplicates="drop")
    out["broadrise_choppy_h5_by_zrise_half"] = R5.groupby("zq").apply(ct)
    out["broadrise_choppy_h5_by_year"] = R5.groupby("year").apply(ct)
    # all broad moves: corr of signed 3d move with forward unusual, h5
    M = A[(A["h"] == 5)].copy()
    M["broad"] = ((M["r3"] > 0) & (M["share"] > 0.5)) | ((M["r3"] < 0) & (M["share"] < 0.5))
    M["z"] = M["r3"] / (M["sd"] * np.sqrt(3))
    M["u_dir"] = np.sign(M["r3"]) * M["u"]
    out["h5_u_in_direction_of_3d_move_by_broad"] = M.groupby("broad").apply(lambda d: ct(d, "u_dir"))
    return out
