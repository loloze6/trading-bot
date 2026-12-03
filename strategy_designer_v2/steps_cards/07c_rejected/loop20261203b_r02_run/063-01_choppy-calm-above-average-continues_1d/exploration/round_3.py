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
            z = (dist - dist.rolling(60, min_periods=20).mean()) / dist.rolling(60, min_periods=20).std()
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if i + h >= n or pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, reg=bool(reg.iloc[i]), dist=dist.iloc[i],
                                     z=z.iloc[i], fwd=fwd.iloc[i], day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows).dropna(subset=["dist", "z", "fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    cc = df[df.reg].copy()

    def tday(sub, col):
        m = sub[col].mean()
        ds = (sub[col] - m).groupby(sub["day"]).sum()
        D = len(ds)
        if D < 3:
            return np.nan, D
        se = np.sqrt((ds ** 2).sum() * D / (D - 1)) / len(sub)
        return m / se, D

    out = {}
    res = []
    for h in (3, 5, 10, 20):
        for name, sig in (("z_above_tested", lambda s: s["z"].clip(lower=0)),
                          ("z_below_mirror", lambda s: (-s["z"]).clip(lower=0)),
                          ("dist_below_depth", lambda s: (-s["dist"]).clip(lower=0))):
            sub = cc[cc.h == h].copy()
            sub["sig"] = sig(sub)
            sub = sub[sub.sig > 0]
            if len(sub) < 6:
                continue
            sub["p"] = sub["sig"] * sub["ex"]
            sub["pt"] = sub["sig"] * sub["fwd"]
            t1, D = tday(sub, "p")
            t2, _ = tday(sub, "pt")
            tex, _ = tday(sub, "ex")
            s = stats.linregress(sub["sig"], sub["ex"])
            res.append(dict(h=h, sig=name, n=len(sub), days=D, coins=sub.coin.nunique(),
                            mean_ex=sub["ex"].mean(), t_ex=tex, mean_sigex=sub["p"].mean(), t_sigex=t1,
                            mean_sigtot=sub["pt"].mean(), t_sigtot=t2, slope=s.slope, t_slope=s.slope / s.stderr))
    out["signals"] = pd.DataFrame(res)
    sub = cc[cc.h.isin([5, 10])].copy()
    sub["zb"] = pd.cut(sub["z"], [-99, -1.5, -0.5, 0.5, 1.5, 99])
    out["z_buckets"] = sub.groupby(["h", "zb"], observed=True).agg(
        n=("ex", "size"), coins=("coin", "nunique"), days=("day", "nunique"),
        mean_ex=("ex", "mean"), mean_tot=("fwd", "mean"))
    return out
