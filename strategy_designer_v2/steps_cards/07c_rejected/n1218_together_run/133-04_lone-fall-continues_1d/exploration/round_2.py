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
            n = valid.sum(axis=1)
            sfall = ((orr < 0) & valid).sum(axis=1) / n.replace(0, np.nan)
            srise = ((orr > 0) & valid).sum(axis=1) / n.replace(0, np.nan)
            r3 = c / c.shift(3) - 1
            for h in [1, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                rows.append(pd.DataFrame({"coin": coin, "w": w, "h": h,
                    "ts": df["timestamp"].values[idx], "r3": r3.values[idx],
                    "sf": sfall.values[idx], "sr": srise.values[idx], "nother": n.values[idx],
                    "fwd": fwd.values[idx],
                    "trend": df["regime_trend"].values[idx], "agit": df["regime_agitation"].values[idx]}))
    A = pd.concat(rows).dropna(subset=["r3", "sf", "fwd"])
    A = A[(A.nother >= 1) & (A.r3 != 0)]
    A["drift"] = A.groupby(["coin", "h"])["fwd"].transform("mean")
    A["u"] = A["fwd"] - A["drift"]
    A["sgn"] = np.sign(A.r3)
    A["urev"] = -A.sgn * A.u          # + = the move is given back
    A["agree"] = np.where(A.r3 < 0, A.sf, A.sr)  # share of others moving with the coin
    A["own"] = np.where(A.r3 < 0, "fall", "rise")
    A["ag"] = pd.cut(A.agree, [-0.01, 0.34, 0.67, 1.0], labels=["alone", "split", "broad"])

    def ct(g, col="urev"):
        x = g[col]; m = x.mean()
        d = (x - m).groupby(g["ts"]).sum(); G = len(d)
        se = np.sqrt((d ** 2).sum() * G / max(G - 1, 1)) / len(x) if G > 1 else np.nan
        return pd.Series({"n": len(x), "days": G, "mean%": 100 * m, "t": m / se if se else np.nan})

    out = {}
    out["reversal(+) by h, agreement"] = A.groupby(["h", "ag"]).apply(ct).round(3)
    out["reversal(+) by h, own side, agreement"] = A.groupby(["h", "own", "ag"]).apply(ct).round(3)
    B = A[A.ag == "broad"]
    out["broad: reversal by h, trend"] = B.groupby(["h", "trend"]).apply(ct).round(3)
    B5 = B[B.h == 3].copy()
    B5["absq"] = pd.qcut(B5.r3.abs(), 3, labels=["small", "mid", "large"])
    out["broad h3: reversal by size of own move"] = B5.groupby(["own", "absq"]).apply(ct).round(3)
    L = A[(A.own == "fall") & (A.sf <= 0.5)]
    out["lone fall: continuation(-urev) by h, trend"] = L.assign(c=-L.urev).groupby(["h", "trend"]).apply(lambda g: ct(g, "c")).round(3)
    out["lone fall: by h, nother>=1"] = L.assign(c=-L.urev).groupby("h").apply(lambda g: ct(g, "c")).round(3)
    return out
