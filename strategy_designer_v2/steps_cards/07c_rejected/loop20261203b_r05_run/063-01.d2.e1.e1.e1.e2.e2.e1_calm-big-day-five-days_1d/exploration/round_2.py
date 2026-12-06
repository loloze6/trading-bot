def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [3, 5, 10]
    drift, sd = {}, {}
    for coin, wins in bars.items():
        for h in H:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(allr); sd[(coin, h)] = np.std(allr, ddof=1)
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; r1 = c.pct_change()
            z = r1 / r1.rolling(20, min_periods=20).std()
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(df["timestamp"]); yr = ts.dt.year.values; day = ts.dt.floor("D").values
            cv = c.values; zv = z.values
            for h in H:
                for off in range(h):
                    for i in range(off, len(df) - h, h):
                        if not rc[i] or not np.isfinite(zv[i]):
                            continue
                        fr = cv[i + h] / cv[i] - 1
                        ex = fr - drift[(coin, h)]
                        rows.append(dict(coin=coin, win=w, year=yr[i], day=day[i], h=h, off=off,
                                         z=zv[i], ex=ex, tot=fr, st=ex / sd[(coin, h)]))
    R = pd.DataFrame(rows)

    def tclust(g):
        n = len(g)
        if g["day"].nunique() < 3: return np.nan
        m = g["ex"].mean()
        s = g.groupby("day")["ex"].sum(); k = g.groupby("day").size()
        se = np.sqrt(((s - k * m) ** 2).sum()) / n
        return m / se if se > 0 else np.nan

    def summ(g):
        sl = np.polyfit(g["z"], g["ex"], 1)[0] if len(g) > 3 else np.nan
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_ex=g["ex"].mean(),
                              mean_tot=g["tot"].mean(), strength=g["st"].mean(), t=tclust(g), slope=sl))
    out = {}
    up = R[R.z > 0].copy()
    out["up_by_h_offset"] = up.groupby(["h", "off"]).apply(summ)
    up["zb"] = pd.cut(up["z"], [0, 0.5, 1, 1.5, 2, np.inf])
    u0 = up[up.off == 0]
    out["up_h_zb_off0"] = u0.groupby(["h", "zb"], observed=True).apply(summ)
    big = u0[u0.z > 1.5]
    out["big_h5_coin"] = big[big.h == 5].groupby("coin").apply(summ)
    out["big_h5_year"] = big[big.h == 5].groupby("year").apply(summ)
    out["big_h10_year"] = big[big.h == 10].groupby("year").apply(summ)
    out["up_h5_off0_year_slope"] = u0[u0.h == 5].groupby("year").apply(summ)
    return out
