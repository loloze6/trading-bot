def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(30, min_periods=20).std()
            hi20 = c.rolling(20, min_periods=10).max()
            b["slip"] = (c / hi20 - 1) / vol
            b["r5s"] = (c / c.shift(5) - 1) / (vol * np.sqrt(5))
            b["r20s"] = (c / c.shift(20) - 1) / (vol * np.sqrt(20))
            b["r1s"] = r1 / vol
            b["volrel"] = vol / r1.rolling(90, min_periods=40).std()
            rng = (b["high"] - b["low"]) / c
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["rngs"] = rng / vol
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, rc=b.loc[i, "rc"], fwd=fwd[i],
                                     slip=b.loc[i, "slip"], r5s=b.loc[i, "r5s"], r20s=b.loc[i, "r20s"],
                                     r1s=b.loc[i, "r1s"], volrel=b.loc[i, "volrel"], clv=b.loc[i, "clv"],
                                     rngs=b.loc[i, "rngs"], wd=b.loc[i, "wd"],
                                     day=str(pd.to_datetime(b.loc[i, "timestamp"]).date())))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    rc = df[df.rc].dropna(subset=["ex"])
    out = {}
    out["counts"] = rc.groupby("h").size()
    res = []
    for h in (5, 10, 20):
        s = rc[rc.h == h]
        for f in ["slip", "r5s", "r20s", "r1s", "volrel", "clv", "rngs"]:
            t = s.dropna(subset=[f])
            if len(t) < 20: continue
            rho, p = stats.spearmanr(t[f], t["ex"])
            q = pd.qcut(t[f], 3, labels=False, duplicates="drop")
            g = t.groupby(q)["ex"].mean()
            res.append(dict(h=h, f=f, n=len(t), rho=round(rho, 3), p=round(p, 3),
                            q_lo=round(g.iloc[0], 4), q_mid=round(g.iloc[1], 4) if len(g) > 2 else np.nan,
                            q_hi=round(g.iloc[-1], 4)))
    out["feature_tests_rising_calm"] = pd.DataFrame(res)
    s = rc[rc.h == 5]
    out["wd_5d_ex"] = s.groupby("wd")["ex"].agg(["mean", "count"])
    out["coin_20d"] = rc[rc.h == 20].groupby("coin")["ex"].agg(["mean", "count"])
    out["coin_20d_fwd"] = rc[rc.h == 20].groupby("coin")["fwd"].agg(["mean", "count"])
    # daily coin returns in rising calm, by weekday and window-level
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            nr = c.shift(-1) / c - 1
            m = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            wd = pd.to_datetime(b["timestamp"]).dt.weekday
            yr = pd.to_datetime(b["timestamp"]).dt.year
            pos = b["postRebalance_current_allocation"]
            dd.append(pd.DataFrame(dict(nr=nr[m], wd=wd[m], yr=yr[m], pos=pos[m], coin=coin)))
    dd = pd.concat(dd).dropna()
    dd["gain"] = dd.pos * dd.nr
    out["rc_next_day_by_wd"] = dd.groupby("wd")["nr"].agg(["mean", "count", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    out["rc_by_year"] = dd.groupby("yr")[["nr", "gain"]].agg(["mean", "count"])
    out["mean_pos"] = dd.pos.mean()
    return out
