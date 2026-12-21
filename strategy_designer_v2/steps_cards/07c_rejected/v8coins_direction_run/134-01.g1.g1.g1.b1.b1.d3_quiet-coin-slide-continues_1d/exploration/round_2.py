def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (5, 10, 20):
            g = []
            for w, b in wins.items():
                c = b["close"].reset_index(drop=True)
                idx = np.arange(0, len(c) - h, h)
                g += list(c.values[idx + h] / c.values[idx] - 1)
            drift[(coin, h)] = np.mean(g) if g else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            n = len(c)
            for t in range(22, n):
                fz = z.iloc[t - 2]
                if not np.isfinite(fz):
                    continue
                d = dict(coin=coin, win=w, pos=t, fz=fz,
                         slide=(c.iloc[t] / c.iloc[t - 2] - 1) / sd.iloc[t - 2],
                         ret3=(c.iloc[t] / c.iloc[t - 3] - 1) / sd.iloc[t - 2],
                         trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                         year=pd.Timestamp(b["timestamp"].iloc[t]).year)
                for h in (5, 10, 20):
                    if t + h < n:
                        d["f%d" % h] = c.iloc[t + h] / c.iloc[t] - 1
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}

    def grid(sub, h):
        sub = sub.dropna(subset=["f%d" % h]).copy()
        sub["cell"] = sub["pos"] // h
        sub = sub.sort_values("pos").groupby(["coin", "win", "cell"]).head(1).copy()
        sub["ex"] = -(sub["f%d" % h] - sub["coin"].map(lambda k: drift[(k, h)]))
        return sub

    def reg(sub, x, label):
        if len(sub) < 6:
            return dict(grp=label, n=len(sub))
        r = stats.linregress(sub[x], sub["ex"])
        return dict(grp=label, n=len(sub), slope=round(r.slope, 4), t=round(r.slope / r.stderr, 2),
                    mean_ex=round(sub["ex"].mean(), 4))

    fc = df[(df.trend == "falling") & (df.agit == "calm")]
    res = []
    for h in (5, 10, 20):
        s = grid(fc[fc.fz <= -2], h)
        res.append(dict(reg(s, "slide", "fc sharp, ex on slide h%d" % h)))
        s2 = grid(fc, h)
        res.append(dict(reg(s2, "slide", "fc all bars, ex on slide h%d" % h)))
        res.append(dict(reg(s2, "ret3", "fc all bars, ex on 3d ret h%d" % h)))
        s3 = grid(fc[fc.slide < 0], h)
        res.append(dict(reg(s3, "fz", "fc slide<0, ex on fz h%d" % h)))
        s4 = grid(df[(df.agit == "calm") & (df.fz <= -2)], h)
        res.append(dict(reg(s4, "slide", "calm any trend sharp, ex on slide h%d" % h)))
        s5 = grid(df[(df.fz <= -2)], h)
        res.append(dict(reg(s5, "slide", "all regimes sharp, ex on slide h%d" % h)))
    out["regressions"] = pd.DataFrame(res)

    s = grid(fc, 10)
    s["slide_q"] = pd.qcut(s["slide"], 5)
    out["fc_all_by_slide10"] = s.groupby("slide_q")["ex"].agg(["count", "mean"])
    s["ret3_q"] = pd.qcut(s["ret3"], 5)
    out["fc_all_by_ret3_10"] = s.groupby("ret3_q")["ex"].agg(["count", "mean"])
    out["fc_all_by_year10"] = s.groupby("year")["ex"].agg(["count", "mean"])
    out["fc_all_by_coin10"] = s.groupby("coin")["ex"].agg(["count", "mean"])
    sh = grid(fc[fc.fz <= -2], 10)
    out["fc_sharp_by_year"] = sh.groupby(["year"])["ex"].agg(["count", "mean"])
    return out
