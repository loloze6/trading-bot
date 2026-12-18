def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            z1 = r1 / vol20.shift(1)
            orr = O.pct_change()
            mkt1 = orr.mean(axis=1)
            mkt10 = np.log(O / O.shift(10)).mean(axis=1)
            own10 = np.log(c / c.shift(10))
            own3 = c / c.shift(3) - 1
            z3 = own3 / (vol20.shift(3) * np.sqrt(3))
            alloc = b["postRebalance_current_allocation"].astype(float)
            gain = alloc * (c.shift(-1) / c - 1)
            df = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                               "z1": z1, "z3": z3, "mkt1": mkt1, "mkt10": mkt10, "own10": own10,
                               "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1, "f5": c.shift(-5) / c - 1,
                               "gain": gain, "alloc": alloc,
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str)})
            df["pos"] = np.arange(len(df))
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def tab(df, key, col, h):
        g = df[df["pos"] % h == 0].dropna(subset=[col])
        dr = D[D["pos"] % h == 0].groupby("coin")[col].mean()
        g = g.copy(); g["ex"] = g[col] - g["coin"].map(dr)
        res = []
        for k, s in g.groupby(key, observed=True):
            ds = s.groupby("ts")["ex"].sum(); nd = len(ds)
            t = ds.mean() / (ds.std() / np.sqrt(nd)) if nd > 2 else np.nan
            res.append({"grp": str(k), "n": len(s), "days": nd, "mean_ex%": round(100 * s["ex"].mean(), 3),
                        "t_day": round(t, 2)})
        return pd.DataFrame(res)
    D["zq"] = pd.cut(D["z1"], [-99, -2, -1, 1, 2, 99])
    D["z3q"] = pd.cut(D["z3"], [-99, -2, -1, 1, 2, 99])
    D["zq_agit"] = D["agit"] + "_" + D["zq"].astype(str)
    D["zq_trend"] = D["trend"] + "_" + D["zq"].astype(str)
    D["mq"] = pd.qcut(D["mkt10"], 5, labels=False)
    D["mq_trend"] = D["trend"] + "_" + D["mq"].astype(str)
    D["m1q"] = pd.cut(D["mkt1"] / D.groupby("coin")["mkt1"].transform("std"), [-99, -2, -1, 1, 2, 99])
    D["coin_zq"] = D["zq"].astype(str)
    out["z1 -> f1 by agitation"] = tab(D, "zq_agit", "f1", 1)
    out["z1 -> f5"] = tab(D, "zq", "f5", 5)
    out["z1 -> f2 by trend"] = tab(D, "zq_trend", "f2", 2)
    out["z3 -> f5"] = tab(D, "z3q", "f5", 5)
    out["mkt10 q -> f5 by trend"] = tab(D, "mq_trend", "f5", 5)
    out["mkt1 z -> f1"] = tab(D, "m1q", "f1", 1)
    # z1 by window half
    D["half"] = np.where(D["win"].str[1:].astype(int) <= 12, "w1-12", "w13-18")
    D["zq_half"] = D["half"] + "_" + D["zq"].astype(str)
    out["z1 -> f1 by window half"] = tab(D, "zq_half", "f1", 1)
    # book: largest gains/losses, what precedes
    B = D[D["alloc"].abs() > 0].dropna(subset=["gain"]).copy()
    B["gq"] = pd.qcut(B["gain"], 10, labels=False, duplicates="drop")
    out["book decile vs state"] = B.groupby("gq").agg(n=("gain", "size"), gain_bp=("gain", lambda x: 1e4 * x.mean()),
                                                     z1=("z1", "mean"), own10=("own10", "mean"),
                                                     mkt10=("mkt10", "mean"), alloc=("alloc", "mean")).round(3)
    out["book by trend"] = B.groupby("trend").agg(n=("gain", "size"), gain_bp=("gain", lambda x: 1e4 * x.mean()),
                                                  t=("gain", lambda x: x.mean() / x.std() * np.sqrt(len(x)))).round(2)
    return out
