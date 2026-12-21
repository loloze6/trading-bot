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
            omean = Or3.mean(axis=1)
            year = pd.to_datetime(b["timestamp"]).dt.year
            for h in [1, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "ts": b["timestamp"].values,
                                  "r3": r3.values, "share": share.values, "omean": omean.values,
                                  "fwd": fwd.values, "trend": b["regime_trend"].values,
                                  "agit": b["regime_agitation"].values, "year": year.values}).iloc[idx]
                recs.append(d)
    A = pd.concat(recs, ignore_index=True)
    A = A.dropna(subset=["fwd"])
    A["drift"] = A.groupby(["coin", "h"])["fwd"].transform("mean")
    A["u"] = A["fwd"] - A["drift"]
    A = A.dropna(subset=["r3", "share"])
    A["up"] = np.where(A["r3"] > 0, "coin_up", "coin_down")
    A["breadth"] = pd.cut(A["share"], [-0.01, 0.25, 0.5, 0.75, 1.0], labels=["0-25", "25-50", "50-75", "75-100"])

    out = {}
    t1 = A.groupby(["h", "up", "breadth"], observed=True).apply(ct)
    out["unusual_long_dir_by_h_side_breadth"] = t1

    B = A[A["h"] == 5].copy()
    B["idio"] = B["r3"] - B["omean"]
    B["idio_q"] = B.groupby("coin")["idio"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["h5_by_idio_quintile(coin3d_minus_others)"] = B.groupby("idio_q").apply(ct)
    B["mkt_q"] = B.groupby("coin")["omean"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["h5_by_others_mean3d_quintile"] = B.groupby("mkt_q").apply(ct)

    BR = B[(B["r3"] > 0) & (B["share"] > 0.5)].copy()
    BR["r3_q"] = pd.qcut(BR["r3"], 5, labels=False, duplicates="drop")
    out["h5_broadrise_by_r3_quintile"] = BR.groupby("r3_q").apply(ct)
    out["h5_broadrise_by_trend"] = BR.groupby("trend").apply(ct)
    out["h5_broadrise_by_agit"] = BR.groupby("agit").apply(ct)
    out["h5_broadrise_by_year"] = BR.groupby("year").apply(ct)
    out["h5_broadrise_by_coin"] = BR.groupby("coin").apply(ct)
    BF = B[(B["r3"] < 0) & (B["share"] < 0.5)].copy()
    BF["r3_q"] = pd.qcut(BF["r3"], 5, labels=False, duplicates="drop")
    out["h5_broadfall_by_r3_quintile"] = BF.groupby("r3_q").apply(ct)
    return out
