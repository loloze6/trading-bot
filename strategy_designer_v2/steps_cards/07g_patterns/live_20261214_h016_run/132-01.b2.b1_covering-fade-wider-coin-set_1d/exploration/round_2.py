def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for H in (1, 3, 5, 10):
            allf = []
            for w, b in wins.items():
                c = b["close"].astype(float).reset_index(drop=True)
                fwd = c.shift(-H) / c - 1
                allf.append(fwd.iloc[np.arange(0, len(c), H)].dropna())
            drift[(coin, H)] = pd.concat(allf).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change(); sd20 = r1.rolling(20).std()
            f = pd.DataFrame({"z1": r1 / sd20, "volr": v / v.rolling(20).mean(),
                              "clv": (c - l) / (h - l).replace(0, np.nan),
                              "body": (c - o) / (h - l).replace(0, np.nan),
                              "range_sd": ((h - l) / c) / sd20})
            for H in (1, 3, 5, 10):
                f[f"s{H}"] = -((c.shift(-H) / c - 1) - drift[(coin, H)])
            f["coin"] = coin; f["win"] = int(w[1:]); f["pos"] = np.arange(len(b))
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            f["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(f)
    d = pd.concat(rows)
    ca = d[d["ca"]].copy()

    def ct(x, col):
        x = x.dropna(subset=[col])
        g = (x[col] - x[col].mean()).groupby(x["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / len(x)
        return x[col].mean(), x[col].mean() / se if se > 0 else np.nan, len(x), G

    # clv on CA days, per horizon grid (non-overlap), top vs bottom tercile
    res = {}
    for H in (1, 3, 5, 10):
        x = ca[ca["pos"] % H == 0].dropna(subset=["clv", f"s{H}"])
        q = pd.qcut(x["clv"], 3, labels=False)
        hi = x[q == 2]; lo = x[q == 0]
        rho, p = stats.spearmanr(x["clv"], x[f"s{H}"])
        mh = ct(hi, f"s{H}"); ml = ct(lo, f"s{H}")
        res[f"H{H}"] = {"n": len(x), "rho": rho, "p": p, "hiCLV_mean": mh[0], "hiCLV_t": mh[1],
                        "loCLV_mean": ml[0], "loCLV_t": ml[1],
                        "welch_t": stats.ttest_ind(hi[f"s{H}"], lo[f"s{H}"], equal_var=False).statistic}
    out["clv terciles short excess by horizon (CA days)"] = pd.DataFrame(res).T.round(4)

    # clv by window halves on H=5 grid
    x = ca[ca["pos"] % 5 == 0].dropna(subset=["clv", "s5"])
    x["half"] = np.where(x["win"] <= 9, "w1-9", "w10-18")
    out["clv rho by half H5"] = x.groupby("half").apply(
        lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["clv"], g["s5"])[0]})).round(3)

    # sharp up days (z1>=1.5) in CA, all bars: clv, volume
    up = ca[(ca["z1"] >= 1.5)].dropna(subset=["s5"])
    out["CA up z1>=1.5 all bars"] = pd.Series({"n": len(up), "days": up["day"].nunique(),
        "mean_s5": ct(up, "s5")[0], "t_s5": ct(up, "s5")[1], "mean_s3": ct(up, "s3")[0], "t_s3": ct(up, "s3")[1],
        "rho_volr": stats.spearmanr(up["volr"], up["s5"], nan_policy="omit")[0],
        "rho_clv": stats.spearmanr(up["clv"], up["s5"], nan_policy="omit")[0],
        "rho_z1": stats.spearmanr(up["z1"], up["s5"], nan_policy="omit")[0]}).round(4)
    # sharp down days in CA: do they continue? (short side)
    dn = ca[(ca["z1"] <= -1.5)].dropna(subset=["s5"])
    out["CA down z1<=-1.5 all bars"] = pd.Series({"n": len(dn), "days": dn["day"].nunique(),
        "mean_s5": ct(dn, "s5")[0], "t_s5": ct(dn, "s5")[1], "mean_s1": ct(dn, "s1")[0], "t_s1": ct(dn, "s1")[1],
        "rho_volr": stats.spearmanr(dn["volr"], dn["s5"], nan_policy="omit")[0],
        "rho_clv": stats.spearmanr(dn["clv"], dn["s5"], nan_policy="omit")[0]}).round(4)
    # book on CA: position-day returns vs alloc
    pd_ = ca[ca["alloc"] < 0].dropna(subset=["s1"])
    out["book short days in CA"] = pd.Series({"n": len(pd_), "mean_s1": pd_["s1"].mean(),
                                              "t": ct(pd_, "s1")[1]}).round(5)
    return out
