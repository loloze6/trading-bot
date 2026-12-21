def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        grids = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            h, l, c, o, v = b["high"], b["low"], b["close"], b["open"], b["volume"]
            ph = h.shift(1).rolling(6).max()
            pl = l.shift(1).rolling(6).min()
            rng = (ph - pl)
            vr = v / v.shift(1).rolling(30).mean()
            fwd = c.shift(-3) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": ts, "fwd": fwd,
                "brk_up": c > ph, "brk_dn": c < pl,
                "sweep_hi": (h > ph) & (c <= ph), "sweep_lo": (l < pl) & (c >= pl),
                "pierce_hi": (h - ph) / rng, "back_hi": (h - c) / (h - l).replace(0, np.nan),
                "pierce_lo": (pl - l) / rng, "back_lo": (c - l) / (h - l).replace(0, np.nan),
                "vr": vr, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "ret1": c / c.shift(1) - 1,
                "hour": ts.dt.hour, "wd": ts.dt.weekday,
            })
            df = df.iloc[::3]
            grids.append(df)
        g = pd.concat(grids)
        g["exc"] = g["fwd"] - g["fwd"].mean()
        rows.append(g)
    A = pd.concat(rows).dropna(subset=["exc"])
    A["day"] = A["ts"].dt.floor("D")

    def stat(d, sign=1):
        x = d["exc"] * sign
        n = len(x)
        if n < 30:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan, "days": np.nan})
        m = x.mean()
        dev = (x - m).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t": m / se, "days": dev.size})

    out = {}
    sets = {"brk_up(long)": (A[A.brk_up], 1), "brk_dn(short)": (A[A.brk_dn], -1),
            "sweep_hi(short)": (A[A.sweep_hi], -1), "sweep_lo(long)": (A[A.sweep_lo], 1),
            "all(long)": (A, 1)}
    out["situations"] = pd.DataFrame({k: stat(d, s) for k, (d, s) in sets.items()}).T

    reg = {}
    for k, (d, s) in sets.items():
        for (tr, ag), dd in d.groupby(["trend", "agit"]):
            reg[(k, tr, ag)] = stat(dd, s)
    out["by_regime"] = pd.DataFrame(reg).T.round(3)

    q = {}
    for k, (d, s) in sets.items():
        if k.startswith("all"):
            continue
        dd = d.dropna(subset=["vr"])
        lab = pd.qcut(dd["vr"], 3, labels=["vlo", "vmid", "vhi"])
        for t, ddd in dd.groupby(lab):
            q[(k, "vol", t)] = stat(ddd, s)
        col = "pierce_hi" if "hi" in k or "up" in k else "pierce_lo"
        dd = d.dropna(subset=[col])
        lab = pd.qcut(dd[col], 3, labels=["plo", "pmid", "phi"], duplicates="drop")
        for t, ddd in dd.groupby(lab):
            q[(k, "pierce", t)] = stat(ddd, s)
    out["grades"] = pd.DataFrame(q).T.round(3)

    # large moves
    r = A.dropna(subset=["ret1"])
    lab = pd.qcut(r["ret1"], 10, labels=False)
    out["after_last_bar_decile(long)"] = pd.DataFrame({i: stat(d) for i, d in r.groupby(lab)}).T.round(3)
    out["hour(long)"] = pd.DataFrame({i: stat(d) for i, d in A.groupby("hour")}).T.round(3)
    out["weekday(long)"] = pd.DataFrame({i: stat(d) for i, d in A.groupby("wd")}).T.round(3)
    return out
