def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H_LIST = [3, 5, 10, 20]
    rows = []
    coin_mean = {}
    for coin, ws in bars.items():
        for h in H_LIST:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            ag = b["regime_agitation"].values
            tr = b["regime_trend"].values
            raw = b.get("debug_info.components.broken_low.last_history_value")
            raw = raw.values if raw is not None else np.full(len(b), np.nan)
            c = b["close"].values
            ref = 0.0
            used = set()
            for t in range(len(b)):
                s = -f[t]
                if s <= 0:
                    ref = 0.0
                    continue
                if s - ref >= 2 and ag[t] == "calm":
                    ref = s
                    cell = t // 10
                    if cell in used:
                        continue
                    used.add(cell)
                    r = {"coin": coin, "window": w, "t": t, "absf": abs(f[t]), "raw": raw[t],
                         "trend": tr[t], "year": pd.Timestamp(b["timestamp"].iloc[t]).year,
                         "day": str(pd.Timestamp(b["timestamp"].iloc[t]).date())}
                    for h in H_LIST:
                        if t + h < len(c):
                            r[f"x{h}"] = -(c[t + h] / c[t] - 1 - coin_mean[(coin, h)])
                            r[f"tot{h}"] = -(c[t + h] / c[t] - 1)
                        else:
                            r[f"x{h}"] = np.nan
                            r[f"tot{h}"] = np.nan
                    rows.append(r)
                else:
                    ref = min(ref, s)
    d = pd.DataFrame(rows)

    def clus(sub, col):
        sub = sub.dropna(subset=[col])
        n = len(sub)
        if n < 3:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan, "days": 0})
        m = sub[col].mean()
        e = sub[col] - m
        S = e.groupby(sub["day"]).sum()
        se = np.sqrt((S ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": sub["day"].nunique()})

    out = {}
    out["by horizon"] = pd.DataFrame({h: clus(d, f"x{h}") for h in H_LIST}).T
    out["by horizon total"] = pd.DataFrame({h: clus(d, f"tot{h}") for h in H_LIST}).T
    out["by coin x10"] = d.groupby("coin").apply(lambda s: clus(s, "x10"))
    out["by window x10"] = d.groupby("window").apply(lambda s: clus(s, "x10"))
    out["by year x10"] = d.groupby("year").apply(lambda s: clus(s, "x10"))
    out["by trend x10"] = d.groupby("trend").apply(lambda s: clus(s, "x10"))
    out["by trend x20"] = d.groupby("trend").apply(lambda s: clus(s, "x20"))
    d["fq"] = pd.qcut(d["absf"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by |forecast| quartile x10"] = d.groupby("fq").apply(lambda s: clus(s, "x10"))
    dr = d.dropna(subset=["raw"])
    if len(dr) > 20:
        dr = dr.assign(rq=pd.qcut(dr["raw"].rank(method="first"), 4, labels=["r1", "r2", "r3", "r4"]))
        out["by raw value quartile x10"] = dr.groupby("rq").apply(lambda s: clus(s, "x10"))
        out["by raw quartile x20"] = dr.groupby("rq").apply(lambda s: clus(s, "x20"))
    return out
