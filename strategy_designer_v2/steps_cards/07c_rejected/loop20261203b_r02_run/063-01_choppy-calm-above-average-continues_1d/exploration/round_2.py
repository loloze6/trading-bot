def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sma = c.rolling(20).mean()
            sd = r.rolling(20).std()
            dist = (c / sma - 1) / sd
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (2, 3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if i + h >= n or pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, reg=bool(reg.iloc[i]),
                                     dist=dist.iloc[i], fwd=fwd.iloc[i],
                                     day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows).dropna(subset=["dist", "fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    cc = df[df.reg].copy()

    def tday(sub, col):
        d = sub.groupby("day")[col].sum()
        cnt = sub.groupby("day")[col].count()
        m = sub[col].mean()
        dev = (sub[col] - m)
        ds = dev.groupby(sub["day"]).sum()
        D = len(ds)
        if D < 3:
            return np.nan, D
        se = np.sqrt((ds ** 2).sum() * D / (D - 1)) / len(sub)
        return m / se, D

    out = {}
    res = []
    for h in (2, 3, 5, 10, 20):
        for name, sub in (("below", cc[(cc.h == h) & (cc.dist <= 0)]),
                          ("above", cc[(cc.h == h) & (cc.dist > 0)])):
            if len(sub) < 6:
                continue
            # graded long signal: below side, depth = -dist; above side, dist
            sig = -sub["dist"] if name == "below" else sub["dist"]
            sub = sub.assign(sig=sig, prod=sig * sub["ex"], prodtot=sig * sub["fwd"])
            t1, D = tday(sub, "prod")
            t2, _ = tday(sub, "prodtot")
            s = stats.linregress(sub["sig"], sub["ex"])
            res.append(dict(h=h, side=name, n=len(sub), days=D, mean_sigxex=sub["prod"].mean(), t_day=t1,
                            mean_sigxtot=sub["prodtot"].mean(), t_tot=t2,
                            slope_on_depth=s.slope, t_slope=s.slope / s.stderr,
                            corr=sub["sig"].corr(sub["ex"])))
    out["graded_by_side_h"] = pd.DataFrame(res)
    # below side, finer buckets, h 5 and 10, total and excess, coins represented
    sub = cc[(cc.dist <= 0) & cc.h.isin([5, 10])].copy()
    sub["bucket"] = pd.cut(sub["dist"], [-99, -2.5, -1.5, -0.75, 0])
    out["below_buckets"] = sub.groupby(["h", "bucket"], observed=True).agg(
        n=("ex", "size"), coins=("coin", "nunique"), days=("day", "nunique"),
        mean_ex=("ex", "mean"), mean_tot=("fwd", "mean"))
    # below side per coin, h5: corr depth vs ex
    s5 = cc[(cc.h == 5) & (cc.dist <= 0)]
    out["below_h5_coin"] = s5.groupby("coin").apply(lambda x: pd.Series(dict(
        n=len(x), corr_depth_ex=(-x["dist"]).corr(x["ex"]), mean_ex=x["ex"].mean())))
    s5w = s5.copy()
    s5w["wi"] = s5w["w"]
    out["below_h5_window"] = s5w.groupby("wi").apply(lambda x: pd.Series(dict(
        n=len(x), corr_depth_ex=(-x["dist"]).corr(x["ex"]) if len(x) > 2 else np.nan, mean_ex=x["ex"].mean())))
    # outside regime, below side graded, for contrast
    res = []
    oo = df[~df.reg]
    for h in (5, 10):
        for name, sub in (("below", oo[(oo.h == h) & (oo.dist <= 0)]), ("above", oo[(oo.h == h) & (oo.dist > 0)])):
            sig = -sub["dist"] if name == "below" else sub["dist"]
            s = stats.linregress(sig, sub["ex"])
            res.append(dict(h=h, side=name, n=len(sub), slope_on_depth=s.slope, t=s.slope / s.stderr))
    out["outside"] = pd.DataFrame(res)
    return out
