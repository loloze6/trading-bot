def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lo = c.rolling(30).min(); hi = c.rolling(30).max()
            rp = 2 * (c - lo) / (hi - lo) - 1
            rp5 = rp.shift(5)
            dist_hi = c / hi - 1
            off_lo = c / lo - 1
            vol = np.log(c).diff().rolling(30).std() * np.sqrt(30)
            ret5 = c / c.shift(5) - 1
            ret30 = c / c.shift(30) - 1
            ts = pd.to_datetime(df["timestamp"])
            for h in [3, 5]:
                fwd = c.shift(-h) / c - 1
                idx_all = np.arange(0, len(df), h)
                drift.setdefault((coin, h), []).extend(fwd.iloc[idx_all].dropna().tolist())
                for off in range(h):
                    idx = np.arange(off, len(df), h)
                    sub = pd.DataFrame({"coin": coin, "w": w, "h": h, "off": off,
                        "rp": rp.iloc[idx].values, "drp": (rp - rp5).iloc[idx].values,
                        "dhi": (dist_hi / vol).iloc[idx].values, "olo": (off_lo / vol).iloc[idx].values,
                        "r5": (ret5 / vol).iloc[idx].values, "r30": (ret30 / vol).iloc[idx].values,
                        "fwd": fwd.iloc[idx].values,
                        "tr": df["regime_trend"].iloc[idx].values, "ag": df["regime_agitation"].iloc[idx].values,
                        "day": ts.iloc[idx].dt.floor("D").values})
                    rows.append(sub)
    d = pd.concat(rows).dropna(subset=["rp", "fwd", "dhi", "r30"])
    d["drift"] = [np.mean(drift[(a, b)]) for a, b in zip(d.coin, d.h)]
    d["ex"] = d.fwd - d.drift
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")]
    def slope(s, x):
        s = s.dropna(subset=[x])
        if len(s) < 20: return pd.Series({"n": len(s)})
        xv = s[x].values; y = s.ex.values
        X = np.column_stack([np.ones_like(xv), xv])
        b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame({"d": s.day.values, "a": X[:, 0]*e, "b": X[:, 1]*e}).groupby("d")[["a","b"]].sum().values
        G = len(g); V = XtXi @ (g.T @ g) @ XtXi * G / max(G-1, 1)
        return pd.Series({"n": len(s), "days": G, "slope": b[1], "t": b[1]/np.sqrt(V[1,1])})
    out = {}
    tab = []
    for h in [3, 5]:
        for off in range(h):
            s = ca[(ca.h == h) & (ca.off == off)]
            for x in ["rp", "drp", "dhi", "olo", "r5", "r30"]:
                r = slope(s, x); r["h"] = h; r["off"] = off; r["x"] = x
                tab.append(r)
    t = pd.DataFrame(tab)
    out["CA slope t by measure, h, grid offset"] = t.pivot_table(index=["h", "x"], columns="off", values="t").round(2)
    out["CA slope by measure, h, grid offset (x1000)"] = (t.pivot_table(index=["h", "x"], columns="off", values="slope") * 1000).round(2)
    c5 = ca[(ca.h == 5) & (ca.off == 0)].copy()
    c5["half"] = np.where(c5.rp > 0, "upper", "lower")
    g = c5.groupby("half").ex
    out["CA h5 off0 upper vs lower half"] = g.agg(["count", "mean", "median"])
    out["Welch upper minus lower t"] = float(stats.ttest_ind(c5[c5.rp > 0].ex, c5[c5.rp <= 0].ex, equal_var=False).statistic)
    c5["drpq"] = pd.qcut(c5.drp, 3, labels=["fell in range", "mid", "rose in range"])
    out["CA h5 off0 by 5-day change of range position"] = c5.groupby("drpq").ex.agg(["count", "mean"])
    out["CA h5 off0 by half x change"] = c5.groupby(["half", "drpq"]).ex.agg(["count", "mean"])
    c5["r30q"] = pd.qcut(c5.r30, 3, labels=["low", "mid", "high"])
    out["CA h5 off0 by 30-day return tercile (vol-scaled)"] = c5.groupby("r30q").ex.agg(["count", "mean"])
    return out
