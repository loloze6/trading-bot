def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def build(H):
        rows = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            mu = np.mean(allr)
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                rng = b["high"] - b["low"]
                rr = rng / rng.rolling(20).mean() - 1
                c = b["close"]
                clv = (c - b["low"]) / rng.replace(0, np.nan)
                ret20p = c / c.shift(20) - 1
                fwd = c.shift(-H) / c - 1
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, len(b) - H, H):
                    if b.loc[i, "regime_trend"] == "choppy" and b.loc[i, "regime_agitation"] == "calm":
                        rows.append(dict(coin=coin, win=w, day=ts[i].normalize(), ex=fwd[i] - mu,
                                         rr=rr[i], clv=clv[i], ret20p=ret20p[i], fc=b.loc[i, "forecast"]))
        return pd.DataFrame(rows)
    hz = {}
    for H in [1, 2, 3, 5, 10]:
        d = build(H)
        r = {"n": len(d)}
        for f in ["rr", "clv", "ret20p"]:
            s = d[[f, "ex"]].dropna()
            sl = stats.linregress(s[f], s["ex"])
            r[f + "_t"] = sl.slope / sl.stderr
            r[f + "_sp"] = stats.spearmanr(s[f], s["ex"])[0]
        s = d.dropna(subset=["rr", "clv"])
        s = s.assign(z1=(s.rr - s.rr.mean()) / s.rr.std(), z2=(s.clv - s.clv.mean()) / s.clv.std())
        X = np.column_stack([np.ones(len(s)), s.z1, s.z2])
        beta, res, *_ = np.linalg.lstsq(X, s.ex.values, rcond=None)
        e = s.ex.values - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(s) - 3)
        se = np.sqrt(np.diag(cov))
        r["joint_rr_t"] = beta[1] / se[1]; r["joint_clv_t"] = beta[2] / se[2]
        d2 = s.copy(); d2["narrow"] = d2.rr < 0
        r["narrow_mean"] = d2.loc[d2.narrow, "ex"].mean(); r["wide_mean"] = d2.loc[~d2.narrow, "ex"].mean()
        r["n_narrow"] = int(d2.narrow.sum())
        hz[H] = r
    out["by_horizon"] = pd.DataFrame(hz).T
    # robustness of rr slope over grid offsets at H=5 using all in-regime bars per offset
    offs = {}
    for o in range(5):
        rows = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values; idx = np.arange(0, len(c) - 5, 5)
                allr += list(c[idx + 5] / c[idx] - 1)
            mu = np.mean(allr)
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                rng = b["high"] - b["low"]; rr = rng / rng.rolling(20).mean() - 1
                c = b["close"]; clv = (c - b["low"]) / rng.replace(0, np.nan)
                fwd = c.shift(-5) / c - 1
                for i in range(o, len(b) - 5, 5):
                    if b.loc[i, "regime_trend"] == "choppy" and b.loc[i, "regime_agitation"] == "calm":
                        rows.append(dict(ex=fwd[i] - mu, rr=rr[i], clv=clv[i]))
        d = pd.DataFrame(rows).dropna()
        a = stats.linregress(d.rr, d.ex); bb = stats.linregress(d.clv, d.ex)
        offs[o] = dict(n=len(d), rr_t=a.slope / a.stderr, clv_t=bb.slope / bb.stderr,
                       q_low_rr=d[d.rr <= d.rr.quantile(.25)].ex.mean(), q_high_rr=d[d.rr >= d.rr.quantile(.75)].ex.mean())
    out["offsets_h5"] = pd.DataFrame(offs).T
    return out
