def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        for h in [3, 5, 10]:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            z3 = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            z1 = r1 / sd
            inreg = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            for h in [3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(df) - h, h):
                    if not inreg.iloc[i] or pd.isna(z3.iloc[i]) or pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, f=df["forecast"].iloc[i],
                                     nz3=-z3.iloc[i], nz1=-z1.iloc[i],
                                     ex=fwd.iloc[i] - drift[(coin, h)]))
    d = pd.DataFrame(rows)
    out = {}
    t = []
    for h in [3, 5, 10]:
        s = d[d.h == h]
        for x in ["nz1", "nz3"]:
            for side in ["fall", "all"]:
                g = s[s[x] > 0] if side == "fall" else s
                if len(g) < 8:
                    continue
                r = stats.linregress(g[x], g["ex"])
                t.append(dict(h=h, x=x, side=side, n=len(g), slope=r.slope, t=r.slope / r.stderr,
                              mean_ex=g.ex.mean(), t_mean=stats.ttest_1samp(g.ex, 0).statistic))
    out["slopes"] = pd.DataFrame(t)
    s = d[d.h == 5].copy()
    s["grp"] = np.where(s.f > 0, "forecast>0", "forecast=0")
    out["h5_fpos_vs_zero"] = s.groupby("grp").agg(n=("ex", "size"), ex=("ex", "mean"), sd=("ex", "std"))
    out["h5_by_coin_all_regime"] = s.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["n_regime_bars_by_coin"] = pd.Series({c: int(sum(((df.regime_trend == "falling") & (df.regime_agitation == "agitated")).sum() for df in w.values())) for c, w in bars.items()})
    return out
