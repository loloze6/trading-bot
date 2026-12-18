def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    # coin's normal drift per horizon over grid samples of all windows
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.nanmean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            closes = [b["close"]] + [b[f"other_close_{k}"] for k in range(1, 12) if f"other_close_{k}" in b]
            C = pd.concat(closes, axis=1).astype(float)
            C.columns = range(C.shape[1])
            lr3 = np.log(C / C.shift(3))
            mkt = lr3.mean(axis=1, skipna=True)
            n = lr3.notna().sum(axis=1)
            breadth = ((lr3 > 0).sum(axis=1) - (lr3 < 0).sum(axis=1)) / n.replace(0, np.nan)
            own = lr3[0]
            # usual swing of market 3d move: rolling mean abs over 60
            sw = mkt.abs().rolling(60, min_periods=20).mean().shift(1)
            z = mkt / sw
            c = b["close"].values.astype(float)
            L = len(c)
            for h in H:
                idx = np.arange(0, L - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, win=w, h=h, day=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     mkt=mkt.iloc[i], br=breadth.iloc[i], z=z.iloc[i],
                                     own=own.iloc[i], lag=mkt.iloc[i] - own.iloc[i],
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     fwdm=(np.log(C.iloc[i + h] / C.iloc[i]).mean())))
    df = pd.DataFrame(rows).dropna(subset=["mkt", "ex", "z"])
    def summ(g):
        d = g.groupby("day")["ex"].mean()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(d), mean_ex_pct=100 * g["ex"].mean(), t_day=t,
                              mkt_fwd_pct=100 * g["fwdm"].mean()))
    out = {}
    up = df[(df.mkt > 0) & (df.br > 0)]
    dn = df[(df.mkt < 0) & (df.br < 0)]
    out["broad_up_by_h"] = up.groupby("h").apply(summ)
    out["broad_down_by_h"] = dn.groupby("h").apply(summ)
    u3 = up[up.h == 3].copy()
    u3["zq"] = pd.qcut(u3.z, 3, labels=["low", "mid", "high"])
    out["up3_by_z_tercile"] = u3.groupby("zq").apply(summ)
    for h in H:
        uh = up[up.h == h].copy()
        uh["lagq"] = pd.qcut(uh.lag, 3, labels=["leader", "mid", "laggard"])
        out[f"up{h}_by_lag_tercile"] = uh.groupby("lagq").apply(summ)
        dh = dn[dn.h == h].copy()
        dh["lagq"] = pd.qcut(-dh.lag, 3, labels=["leader_down", "mid", "laggard_notfallen"])
        out[f"down{h}_by_lag_tercile"] = dh.groupby("lagq").apply(summ)
    out["up3_by_trend"] = u3.groupby("trend").apply(summ)
    out["up3_by_year"] = u3.groupby("year").apply(summ)
    return out
