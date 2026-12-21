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
            df = pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D"),
                               "year": ts.dt.year, "r": r, "absz": z.abs(),
                               "trend": b["regime_trend"], "fc": b["forecast"].astype(float),
                               "x1": c.shift(-1) / c - 1 - mu, "s": s})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d = d[d["trend"] == "rising"].dropna(subset=["absz", "x1"])
    sh = d[d["absz"] >= 1].copy()
    sh["sign"] = np.where(sh["r"] > 0, "up", "down")
    out = {}
    out["corr forecast vs absz on shocks"] = f"{sh[['fc','absz']].corr().iloc[0,1]:.3f}; share fc>0 {(sh['fc']>0).mean():.3f}"
    fcp = sh[sh["fc"] > 0]
    lr = stats.linregress(fcp["fc"], fcp["x1"])
    out["slope x1 on forecast (fc>0)"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f} n {len(fcp)}"
    lr = stats.linregress(fcp["absz"], fcp["x1"])
    out["slope x1 on absz (fc>0)"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f}"
    # robustness: winsorise x1 at 1/99 pct
    lo, hi = sh["x1"].quantile([0.01, 0.99])
    sh["xw"] = sh["x1"].clip(lo, hi)
    def tday(sub, col):
        g = sub.groupby("day")[col].sum()
        return pd.Series({"n": len(sub), "days": len(g), "mean": sub[col].mean(),
                          "median": sub[col].median(), "t": g.mean()/(g.std(ddof=1)/np.sqrt(len(g)))})
    out["shock winsorised all"] = tday(sh, "xw").to_frame().T
    out["shock winsorised by sign"] = sh.groupby("sign").apply(lambda x: tday(x, "xw"))
    sh["big"] = np.where(sh["absz"] >= 1.5, "absz>=1.5", "1-1.5")
    out["winsorised by size"] = sh.groupby(["big"]).apply(lambda x: tday(x, "xw"))
    out["winsorised by size x sign"] = sh.groupby(["big", "sign"]).apply(lambda x: tday(x, "xw"))
    lr = stats.linregress(sh["absz"], sh["xw"])
    out["slope xw on absz, shocks"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f}"
    nd = sh[sh["coin"] != "DOGEUSD"]
    out["ex-DOGE raw"] = tday(nd, "x1").to_frame().T
    lr = stats.linregress(nd["absz"], nd["x1"])
    out["ex-DOGE slope x1 on absz"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f}"
    out["by window group winsorised"] = sh.assign(wg=pd.cut(sh["win"].str[1:].astype(int), [0,6,12,18])).groupby("wg").apply(lambda x: tday(x, "xw"))
    return out
