def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            v = b["volume"].astype(float)
            m1 = v.rolling(30).mean(); m0 = v.shift(30).rolling(30).mean()
            lr = np.log(m1 / m0)
            rec = b.get("debug_info.components.vol_shrink.last_history_value")
            c = b["close"].astype(float)
            n = len(b)
            for h in [1, 3, 5, 10, 20]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if i + h >= n: continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=str(b["timestamp"].iloc[i])[:10],
                                     yr=str(b["timestamp"].iloc[i])[:4],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     lr=lr.iloc[i], lrrec=(rec.iloc[i] if rec is not None else np.nan),
                                     fc=b["forecast"].iloc[i], r=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    # drift per coin per h over all windows
    df["drift"] = df.groupby(["coin", "h"])["r"].transform("mean")
    df["ex"] = df["r"] - df["drift"]
    df["x"] = df["lr"].fillna(df["lrrec"])
    def tclus(s, d):
        g = s.groupby(d).sum(); G = len(g)
        if G < 3: return np.nan
        mu = s.mean(); dev = (s - mu).groupby(d).sum()
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / len(s)
        return mu / se
    res = []
    for (tr, ag, h), g in df.dropna(subset=["x", "r"]).groupby(["tr", "ag", "h"]):
        if len(g) < 30: continue
        rho, p = stats.spearmanr(-g["x"], g["ex"])
        sig = -np.sign(g["x"]) * g["ex"]
        res.append(dict(reg=f"{tr} {ag}", h=h, n=len(g), days=g["day"].nunique(),
                        rho_shrink=round(rho, 3), p=round(p, 3),
                        signmove_pct=round(sig.mean()*100, 3), t=round(tclus(sig, g["day"]), 2),
                        meanex_pct=round(g["ex"].mean()*100, 3), meanraw_pct=round(g["r"].mean()*100, 3)))
    out["by regime x horizon (shrink sign vs excess)"] = pd.DataFrame(res)
    ra = df[(df.tr == "rising") & (df.ag == "agitated")].dropna(subset=["x", "r"]).copy()
    for h in [5, 10, 20]:
        g = ra[ra.h == h].copy()
        g["q"] = pd.qcut(g["x"], 5, labels=["Q1 most shrunk", "Q2", "Q3", "Q4", "Q5 most grown"])
        out[f"RA quintiles h{h}"] = g.groupby("q").agg(n=("r", "size"), x=("x", "mean"),
                                                       ex_pct=("ex", lambda s: s.mean()*100),
                                                       raw_pct=("r", lambda s: s.mean()*100),
                                                       up=("r", lambda s: (s > 0).mean())).round(3)
    g = ra[ra.h == 5]
    bc = []
    for k, gg in g.groupby("coin"):
        if len(gg) < 10: continue
        bc.append(dict(coin=k, n=len(gg), rho=round(stats.spearmanr(-gg["x"], gg["ex"])[0], 3),
                       meanex=round(gg["ex"].mean()*100, 2)))
    out["RA h5 by coin"] = pd.DataFrame(bc)
    by = []
    for k, gg in g.groupby("yr"):
        if len(gg) < 10: continue
        by.append(dict(yr=k, n=len(gg), rho=round(stats.spearmanr(-gg["x"], gg["ex"])[0], 3),
                       meanex=round(gg["ex"].mean()*100, 2), meanraw=round(gg["r"].mean()*100, 2)))
    out["RA h5 by year"] = pd.DataFrame(by)
    out["recorded vs recomputed corr"] = float(ra[["lr", "lrrec"]].corr().iloc[0, 1]) if ra["lrrec"].notna().sum() > 5 else "n/a"
    return out
