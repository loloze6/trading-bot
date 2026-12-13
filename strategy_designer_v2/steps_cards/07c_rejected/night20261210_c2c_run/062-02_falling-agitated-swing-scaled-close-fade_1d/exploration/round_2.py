def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (1, 3, 5)}
        frames = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "dmid": (2 * (c - (hi + lo) / 2) / c) / sd20,
                              "wide": ((hi - lo) / c) / sd20,
                              "r3sd": (c / c.shift(3) - 1) / (sd20 * np.sqrt(3)),
                              "r10sd": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                              "dist20": (c / c.rolling(20).mean() - 1) / sd20,
                              "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")})
            for h in (1, 3, 5):
                fr = c.shift(-h) / c - 1
                f[f"f{h}"] = fr
                allr[h].extend(fr.iloc[::h].dropna().tolist())
            frames.append(f)
        f = pd.concat(frames)
        for h in (1, 3, 5):
            f[f"x{h}"] = -(f[f"f{h}"] - np.mean(allr[h]))
            f[f"raw{h}"] = -f[f"f{h}"]
        rows.append(f)
    d = pd.concat(rows)
    fa = d[d.fa].copy()
    def tstat(s):
        s = s.dropna(); return s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan
    out = {}
    out["FA overall short: x1 mean%, t, n; raw1 mean%"] = pd.Series({
        "x1%": fa.x1.mean() * 100, "x1_t": tstat(fa.x1), "n": fa.x1.notna().sum(),
        "raw1%": fa.raw1.mean() * 100,
        "x3% grid": fa[fa.pos % 3 == 0].x3.mean() * 100, "x3_t": tstat(fa[fa.pos % 3 == 0].x3),
        "x5% grid": fa[fa.pos % 5 == 0].x5.mean() * 100, "x5_t": tstat(fa[fa.pos % 5 == 0].x5)})
    for v in ("r3sd", "r10sd", "dist20", "wide"):
        s = fa[fa[v].notna()].copy()
        s["q"] = pd.qcut(s[v], 5, labels=False)
        g3 = s[s.pos % 3 == 0].groupby("q"); g5 = s[s.pos % 5 == 0].groupby("q")
        out[f"short excess by {v} quintile (FA)"] = pd.DataFrame({
            v: s.groupby("q")[v].mean(), "n": s.groupby("q").size(),
            "x1%": s.groupby("q").x1.mean() * 100, "x1_t": s.groupby("q").x1.apply(tstat),
            "x3%": g3.x3.mean() * 100, "x3_t": g3.x3.apply(tstat),
            "x5%": g5.x5.mean() * 100, "x5_t": g5.x5.apply(tstat), "n5": g5.size()})
    # high close after a 10-day rally
    s = fa[fa.dmid.notna() & fa.r10sd.notna()].copy()
    s["hc"] = np.where(s.dmid > 0, "closeHigh", "closeLow")
    s["run"] = np.where(s.r10sd > 0, "after10dUp", "after10dDown")
    out["x1% by run x close (FA)"] = s.pivot_table(index="run", columns="hc", values="x1", aggfunc="mean") * 100
    out["x1 t by run x close (FA)"] = s.pivot_table(index="run", columns="hc", values="x1", aggfunc=tstat)
    out["x1 n by run x close (FA)"] = s.pivot_table(index="run", columns="hc", values="x1", aggfunc="count")
    out["x1% by window (FA)"] = fa.groupby("win").x1.agg(["mean", "count"])
    return out
