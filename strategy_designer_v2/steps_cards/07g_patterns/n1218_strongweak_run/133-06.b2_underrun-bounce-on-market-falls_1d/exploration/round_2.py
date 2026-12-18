def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            c = b["close"].astype(float); O = b[oc].astype(float)
            r1 = c.pct_change()
            df = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                               "pos": np.arange(len(b)), "r1": r1,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for k in (20, 40, 60):
                df[f"gap{k}"] = c.pct_change(k) - O.pct_change(k).mean(axis=1)
                df[f"own{k}"] = c.pct_change(k)
            for h in (5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"rel{h}"] = df[f"f{h}"] - (O.shift(-h) / O - 1).mean(axis=1)
            df["vol20"] = r1.rolling(20).std()
            df["vrank"] = df["vol20"] / r1.rolling(120, min_periods=60).std()
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    def tday(s, col):
        s = s.dropna(subset=[col])
        n = len(s)
        if n < 10: return (np.nan, n, np.nan, 0)
        m = s[col].mean(); dev = s[col] - m
        ds = dev.groupby(s["day"]).sum(); G = len(ds)
        se = np.sqrt((ds**2).sum() * G / (G - 1)) / n
        return (m, n, m / se, G)
    out = {}
    for h in (5, 10):
        g = A[A["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        tab = []
        for k in (20, 40, 60):
            s = g.dropna(subset=[f"gap{k}"]).copy()
            s["q"] = pd.qcut(s[f"gap{k}"], 5, labels=False)
            for q, ss in s.groupby("q"):
                a = tday(ss, "ex"); b_ = tday(ss, f"rel{h}")
                tab.append({"k": k, "q": q, "n": a[1], "days": a[3], "ex": a[0], "t_ex": a[2], "rel": b_[0], "t_rel": b_[2]})
            # correlation of gap with ex (rank), by year
        out[f"gapk quintile -> {h}d"] = pd.DataFrame(tab)
        s = g.dropna(subset=["gap20", "ex"]).copy()
        s["q"] = pd.qcut(s["gap20"], 5, labels=False)
        lo = s[s["q"] == 0]
        tab = []
        for key, grp in [("trend", "trend"), ("agit", "agit")]:
            for v, ss in lo.groupby(grp):
                a = tday(ss, "ex"); tab.append({"by": key, "v": v, "n": a[1], "ex": a[0], "t": a[2]})
        for y, ss in lo.groupby(lo["ts"].dt.year):
            a = tday(ss, "ex"); tab.append({"by": "year", "v": y, "n": a[1], "ex": a[0], "t": a[2]})
        out[f"lowest gap20 quintile {h}d by regime/year"] = pd.DataFrame(tab)
        # within agitated vs calm: graded? spearman-like quintile slope
        tab = []
        for v, ss in s.groupby("agit"):
            for q, sq in ss.groupby("q"):
                a = tday(sq, "ex"); tab.append({"agit": v, "q": q, "n": a[1], "ex": a[0], "t": a[2]})
        out[f"gap20 quintile x agitation {h}d"] = pd.DataFrame(tab)
    return out
