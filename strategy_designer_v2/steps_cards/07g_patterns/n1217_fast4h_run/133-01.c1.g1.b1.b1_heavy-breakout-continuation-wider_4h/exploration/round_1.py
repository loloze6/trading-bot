def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            h, l, c, v = b["high"], b["low"], b["close"], b["volume"]
            ph = h.shift(1).rolling(6).max(); pl = l.shift(1).rolling(6).min()
            mr = (h - l).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            n = len(b)
            for H in (3, 6, 12):
                b[f"r{H}"] = c.shift(-H) / c - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "ts": pd.to_datetime(b["timestamp"]),
                "up_brk": (c - ph) / mr, "dn_brk": (pl - c) / mr,
                "up_pierce": (h - ph) / mr, "dn_pierce": (pl - l) / mr,
                "vr": vr, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "r3": b["r3"], "r6": b["r6"], "r12": b["r12"],
                "pos_alloc": b["postRebalance_current_allocation"],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D"); D["hour"] = D["ts"].dt.hour
    out = {}
    def tclu(x, day):
        s = pd.Series(x.values).groupby(day.values).sum()
        G = len(s); 
        if G < 3: return np.nan
        se = np.sqrt(s.var(ddof=1) * G) / len(x) * 1
        return x.mean() / (np.sqrt(G / (G - 1)) * np.sqrt(((s - s.mean()*0 - x.mean()*pd.Series(x.values).groupby(day.values).size())**2).sum()) / len(x))
    res = {}
    for H in (3, 6, 12):
        g = D[D["pos"] % H == 0].copy()
        drift = g.groupby("coin")[f"r{H}"].mean()
        g["ex"] = g[f"r{H}"] - g["coin"].map(drift)
        g = g.dropna(subset=["ex", "vr", "up_brk", "dn_brk"])
        g["regime"] = g["trend"].astype(str) + " " + g["agit"].astype(str)
        sig = {
            "upbreak_heavy": (g.up_brk > 0) & (g.vr >= 1.5),
            "upbreak_light": (g.up_brk > 0) & (g.vr < 1.5),
            "dnbreak_heavy": (g.dn_brk > 0) & (g.vr >= 1.5),
            "dnbreak_light": (g.dn_brk > 0) & (g.vr < 1.5),
            "upsweep_reclaim": (g.up_pierce > 0) & (g.up_brk <= 0),
            "dnsweep_reclaim": (g.dn_pierce > 0) & (g.dn_brk <= 0),
            "none": (g.up_pierce <= 0) & (g.dn_pierce <= 0),
        }
        for k, m in sig.items():
            x = g[m]
            if len(x) < 30: continue
            res[(H, k)] = [len(x), x.day.nunique(), x.ex.mean()*100, tclu(x.ex, x.day)]
        G = g
        if H == 3: G3 = g; S3 = sig
    out["by signal and horizon (ex %, raw long excess)"] = pd.DataFrame(res, index=["n","days","ex%","t"]).T.round(3)
    g = G3
    rr = {}
    for k in ["upbreak_heavy","dnbreak_heavy","upsweep_reclaim","dnsweep_reclaim","upbreak_light","dnbreak_light"]:
        x = g[S3[k]]
        for r, y in x.groupby("regime"):
            if len(y) >= 40:
                rr[(k, r)] = [len(y), y.ex.mean()*100, tclu(y.ex, y.day)]
    out["3bar by regime"] = pd.DataFrame(rr, index=["n","ex%","t"]).T.round(3)
    # grading of heavy upbreak by depth and volume terciles
    x = g[S3["upbreak_heavy"]].copy()
    x["dq"] = pd.qcut(x.up_brk, 3, labels=False); x["vq"] = pd.qcut(x.vr, 3, labels=False)
    out["upheavy depth x vol terciles ex%"] = x.pivot_table(index="dq", columns="vq", values="ex", aggfunc="mean").mul(100).round(3)
    y = g[S3["dnbreak_heavy"]].copy()
    y["dq"] = pd.qcut(y.dn_brk, 3, labels=False); y["vq"] = pd.qcut(y.vr, 3, labels=False)
    out["dnheavy depth x vol terciles ex% (long)"] = y.pivot_table(index="dq", columns="vq", values="ex", aggfunc="mean").mul(100).round(3)
    # hour for heavy upbreak
    out["upheavy by hour"] = x.groupby("hour").ex.agg(["count","mean"]).assign(mean=lambda d: d["mean"]*100).round(3)
    # all bars by vol ratio quintile, signed by bar direction? use bar return sign
    return out
