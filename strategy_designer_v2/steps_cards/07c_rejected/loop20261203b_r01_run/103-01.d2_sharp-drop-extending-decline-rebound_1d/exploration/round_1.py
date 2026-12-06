def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20).mean()
            sf = (-r1 / mabs)
            prior5 = (c.shift(1) / c.shift(6) - 1)
            vol5 = r1.rolling(60).std() * np.sqrt(5)
            pd5 = -prior5 / vol5
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["close"] - b["low"]) / rng
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            for h in (1, 3, 5):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "pos": idx,
                                  "ts": b["timestamp"].values[idx],
                                  "fwd": fwd.values[idx], "sf": sf.values[idx],
                                  "pd5": pd5.values[idx], "cl": cl.values[idx],
                                  "reg": reg.values[idx], "fc": b["forecast"].values[idx]})
                rows.append(d)
    D = pd.concat(rows)
    D = D.dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["day"] = pd.to_datetime(D["ts"]).dt.floor("D")
    out = {}
    R = D[D.reg]
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        t = m / (g["ex"].std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": t, "mean_tot_%": 100 * g["fwd"].mean()})
    # by scaled-fall bucket, per horizon (regime only)
    R2 = R.copy()
    R2["sfb"] = pd.cut(R2["sf"], [-np.inf, -1, 0, 0.5, 1, 1.5, 2, np.inf])
    out["regime_by_sf_bucket_h"] = R2.groupby(["h", "sfb"]).apply(summ).round(3)
    # falls only: prior decline sign
    F = R2[R2.sf > 0].copy()
    F["prior"] = np.where(F.pd5 > 0, "prior_fall", "prior_rise")
    out["falls_by_prior_h"] = F.groupby(["h", "prior"]).apply(summ).round(3)
    F["clb"] = pd.cut(F["cl"], [-0.01, 0.25, 0.5, 0.75, 1.01])
    out["falls_by_closeloc_h"] = F.groupby(["h", "clb"]).apply(summ).round(3)
    # correlations of ex with sf among falls, per h
    cr = {}
    for h, g in F.groupby("h"):
        g = g.dropna(subset=["sf", "pd5"])
        cr[h] = {"corr_sf": g["ex"].corr(g["sf"]), "corr_pd5": g["ex"].corr(g["pd5"]),
                 "corr_cl": g["ex"].corr(g["cl"]), "n": len(g)}
    out["falls_corr"] = pd.DataFrame(cr).T.round(3)
    # outside regime: same buckets h=1 and 3 for comparison
    O = D[~D.reg].copy()
    O["sfb"] = pd.cut(O["sf"], [-np.inf, 0, 1, 2, np.inf])
    out["outside_by_sf_h"] = O.groupby(["h", "sfb"]).apply(summ).round(3)
    # by coin, h=3, falls sf>1
    out["falls_sf1_by_coin_h3"] = F[(F.h == 3) & (F.sf > 1)].groupby("coin").apply(summ).round(3)
    out["falls_sf1_by_year_h3"] = F[(F.h == 3) & (F.sf > 1)].groupby(pd.to_datetime(F["ts"]).dt.year).apply(summ).round(3)
    out["regime_all_h"] = R.groupby("h").apply(summ).round(3)
    return out
