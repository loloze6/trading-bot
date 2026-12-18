def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            d1 = []
            for k in oc:
                x = b[f"other_close_{k}"].astype(float)
                d1.append(np.sign(x / x.shift(1) - 1))
            own = np.sign(c / c.shift(1) - 1)
            M = pd.concat(d1 + [own], axis=1)
            netday = M.sum(axis=1, min_count=1) / M.notna().sum(axis=1)
            breadth3 = netday.rolling(3).mean()
            # others' mean 3d return
            o3 = pd.concat([b[f"other_close_{k}"].astype(float).pct_change(3) for k in oc], axis=1).mean(axis=1)
            r3 = c.pct_change(3)
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "ts": b["timestamp"],
                               "r3": r3, "br3": breadth3, "o3": o3, "trend": b["regime_trend"],
                               "agit": b["regime_agitation"]})
            for h in (3, 5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in (3, 5, 10, 20):
        A[f"u{h}"] = A[f"f{h}"] - A[f"f{h}"].where(A["i"] % h == 0).groupby(A["coin"]).transform("mean")
    A["sit"] = np.where(A["r3"] > 0, "up", "down") + "_" + np.where(A["br3"] <= 0, "lone/split", "broad")
    def ct(s, days):
        s = s.dropna(); dd = days.loc[s.index]
        n = len(s); m = s.mean()
        g = (s - m).groupby(dd).sum(); D = len(g)
        se = np.sqrt(D / (D - 1) * (g ** 2).sum()) / n if D > 1 else np.nan
        return m, m / se if se else np.nan, n, D
    out = {}
    for scope, sub in [("rising", A[A.trend == "rising"]), ("all", A)]:
        res = []
        for h in (3, 5, 10, 20):
            g = sub[(sub.i % h == 0)]
            for s, gg in g.groupby("sit"):
                m, t, n, D = ct(gg[f"u{h}"], gg["ts"])
                res.append({"h": h, "sit": s, "mean_unusual": round(m, 4), "t": round(t, 2), "n": n, "days": D})
        out[f"by_situation_{scope}"] = pd.DataFrame(res)
    # rising regime, up 3d, 10d: by breadth tercile and r3 tercile
    R = A[(A.trend == "rising") & (A.i % 10 == 0) & (A.r3 > 0)].dropna(subset=["u10", "br3"])
    R["brq"] = pd.qcut(R["br3"], 3, labels=["low", "mid", "high"], duplicates="drop")
    R["r3q"] = pd.qcut(R["r3"], 3, labels=["small", "mid", "big"])
    out["rising_up_u10_by_breadth_x_size"] = R.pivot_table(index="r3q", columns="brq", values="u10", aggfunc="mean").round(4)
    out["rising_up_count"] = R.pivot_table(index="r3q", columns="brq", values="u10", aggfunc="count")
    # relative move: coin r3 minus others' r3, rising regime, 10d
    Q = A[(A.trend == "rising") & (A.i % 10 == 0)].dropna(subset=["u10", "r3", "o3"]).copy()
    Q["rel"] = Q["r3"] - Q["o3"]
    Q["relq"] = pd.qcut(Q["rel"], 5, labels=False)
    res = []
    for q, gg in Q.groupby("relq"):
        m, t, n, D = ct(gg["u10"], gg["ts"]); res.append({"rel_q": q, "rel_mean": round(gg.rel.mean(), 4), "u10": round(m, 4), "t": round(t, 2), "n": n})
    out["rising_u10_by_relative_3d"] = pd.DataFrame(res)
    Q["o3q"] = pd.qcut(Q["o3"], 5, labels=False)
    res = []
    for q, gg in Q.groupby("o3q"):
        m, t, n, D = ct(gg["u10"], gg["ts"]); res.append({"others3d_q": q, "o3_mean": round(gg.o3.mean(), 4), "u10": round(m, 4), "t": round(t, 2), "n": n})
    out["rising_u10_by_others_3d"] = pd.DataFrame(res)
    # per coin, lone up in rising, 10d
    L = A[(A.trend == "rising") & (A.i % 10 == 0) & (A.sit == "up_lone/split")]
    out["lone_up_rising_u10_by_coin"] = L.groupby("coin")["u10"].agg(["mean", "count"]).round(4)
    return out
