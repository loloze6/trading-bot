def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s = r.rolling(20).std()
            z = r / s
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D"),
                               "year": ts.dt.year, "r": r, "z": z, "absz": z.abs(),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"], "mu": mu, "pos": np.arange(len(b))})
            for h in (1, 2, 3, 5):
                df[f"x{h}"] = b[f"f{h}"] - h * mu
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d = d[d["trend"] == "rising"].dropna(subset=["absz", "x1"])
    d["shock"] = d["absz"] >= 1

    def tday(sub, col="x1"):
        sub = sub.dropna(subset=[col])
        g = sub.groupby("day")[col].sum()
        if len(g) < 3:
            return pd.Series({"n": len(sub), "days": len(g), "mean": sub[col].mean(), "t": np.nan})
        t = g.mean() / (g.std(ddof=1) / np.sqrt(len(g)))
        return pd.Series({"n": len(sub), "days": len(g), "mean": sub[col].mean(), "t": t})

    out = {}
    d["zb"] = pd.cut(d["absz"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["by abs z bucket (rising, all days)"] = d.groupby("zb").apply(tday)
    sh = d[d["shock"]].copy()
    sh["sign"] = np.where(sh["r"] > 0, "up", "down")
    out["shock by sign"] = sh.groupby("sign").apply(tday)
    sh["zb2"] = pd.cut(sh["absz"], [1, 1.5, 2, 3, 100], include_lowest=True)
    out["shock by sign x size"] = sh.groupby(["sign", "zb2"]).apply(tday)
    out["shock by coin"] = sh.groupby("coin").apply(tday)
    out["shock by year"] = sh.groupby("year").apply(tday)
    out["shock by agitation"] = sh.groupby("agit").apply(tday)
    out["shock by agitation x sign"] = sh.groupby(["agit", "sign"]).apply(tday)
    hz = {}
    for h in (1, 2, 3, 5):
        sub = sh[sh["pos"] % h == 0]
        hz[f"h{h}"] = tday(sub, f"x{h}")
    out["shock by horizon (grid)"] = pd.DataFrame(hz).T
    out["non-shock rising"] = tday(d[~d["shock"]]).to_frame().T
    # slope on absz within shocks
    for sg in ("up", "down"):
        s2 = sh[sh["sign"] == sg]
        lr = stats.linregress(s2["absz"], s2["x1"])
        out[f"slope x1 on absz, {sg}"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f} n {len(s2)}"
    lr = stats.linregress(sh["absz"], sh["x1"])
    out["slope x1 on absz, all shocks"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f}"
    lr = stats.linregress(d["absz"], d["x1"])
    out["slope x1 on absz, all rising days"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f}"
    return out
