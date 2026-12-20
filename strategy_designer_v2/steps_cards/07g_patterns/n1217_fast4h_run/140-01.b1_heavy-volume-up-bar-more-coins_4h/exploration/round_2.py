def explore(data):
    import numpy as np, pandas as pd
    allg = []
    for coin, wins in data["bars"].items():
        parts = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["r1"] = c.pct_change()
            b["vr"] = v / v.shift(1).rolling(30, min_periods=30).mean()
            b["r6"] = c.shift(-6) / c - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            parts.append(b)
        B = pd.concat(parts)
        drift = B[B["pos"] % 6 == 0]["r6"].mean()
        sd = B[B["pos"] % 6 == 0]["r6"].std()
        B["ex"] = B["r6"] - drift
        B["exs"] = B["ex"] / sd
        allg.append(B)
    A = pd.concat(allg).dropna(subset=["ex", "vr", "r1"])
    A = A[A["vr"] > 0]
    ts = pd.to_datetime(A["timestamp"])
    A["day"] = ts.dt.floor("D"); A["year"] = ts.dt.year; A["hour"] = ts.dt.hour
    A["lvr"] = np.log(A["vr"])
    A["dir"] = np.where(A["r1"] > 0, "up", "down")
    A["off"] = A["pos"] % 6

    def tmean(s, col="ex"):
        m = s[col].mean(); n = len(s)
        dev = (s[col] - m).groupby(s["day"]).sum(); nd = len(dev)
        se = np.sqrt(nd / (nd - 1) * (dev ** 2).sum()) / n
        return n, nd, m, m / se

    def tslope(s, x, col="ex"):
        X = s[x] - s[x].mean(); y = s[col]
        b = (X * y).sum() / (X ** 2).sum()
        e = y - y.mean() - b * X
        sc = (X * e).groupby(s["day"]).sum(); nd = len(sc)
        se = np.sqrt(nd / (nd - 1) * (sc ** 2).sum()) / (X ** 2).sum()
        return b, b / se

    res = {}
    rows = []
    for off in range(6):
        g = A[A["off"] == off]
        for name, s in [("up light vr<0.8", g[(g.dir == "up") & (g.vr < 0.8)]),
                        ("down heavy vr>=2", g[(g.dir == "down") & (g.vr >= 2)]),
                        ("up heavy vr>=2", g[(g.dir == "up") & (g.vr >= 2)])]:
            n, nd, m, t = tmean(s)
            rows.append({"offset": off, "group": name, "n": n, "days": nd, "mean_ex_%": round(100 * m, 3), "t": round(t, 2)})
    res["by grid offset"] = pd.DataFrame(rows)
    # pooled over one grid per offset; report each group and slope (pooled cases are not independent across offsets; t per offset above)
    rows = []
    for off in range(6):
        g = A[A["off"] == off]
        for name, s in [("up all: slope ex on log vr", g[g.dir == "up"]),
                        ("down all: slope ex on log vr", g[g.dir == "down"]),
                        ("down vr>=1: slope", g[(g.dir == "down") & (g.vr >= 1)]),
                        ("up vr<1: slope", g[(g.dir == "up") & (g.vr < 1)])]:
            b, t = tslope(s, "lvr")
            rows.append({"offset": off, "group": name, "n": len(s), "slope_%_per_logunit": round(100 * b, 3), "t": round(t, 2)})
    res["graded slopes by offset"] = pd.DataFrame(rows)
    g0 = A[A["off"] == 0]
    out = []
    for name, s in [("down heavy", A[(A.dir == "down") & (A.vr >= 2)]), ("up light", A[(A.dir == "up") & (A.vr < 0.8)])]:
        for k, ss in s.groupby(["year"]):
            n, nd, m, t = tmean(ss)
            out.append({"group": name, "year": str(k), "n": n, "days": nd, "mean_ex_%": round(100 * m, 3), "t_overlapping_offsets": round(t, 2)})
        for k, ss in s.groupby(["regime_trend"]):
            n, nd, m, t = tmean(ss)
            out.append({"group": name, "year": "trend " + str(k), "n": n, "days": nd, "mean_ex_%": round(100 * m, 3), "t_overlapping_offsets": round(t, 2)})
    res["all offsets pooled by year and trend"] = pd.DataFrame(out)
    out = []
    for coin, s in A[(A.dir == "down") & (A.vr >= 2)].groupby("coin"):
        n, nd, m, t = tmean(s)
        out.append({"coin": coin, "n": n, "mean_ex_%": round(100 * m, 3), "t": round(t, 2)})
    res["down heavy by coin (all offsets)"] = pd.DataFrame(out)
    out = []
    for coin, s in A[(A.dir == "up") & (A.vr < 0.8)].groupby("coin"):
        n, nd, m, t = tmean(s)
        out.append({"coin": coin, "n": n, "mean_ex_%": round(100 * m, 3), "t": round(t, 2)})
    res["up light by coin (all offsets)"] = pd.DataFrame(out)
    return res
