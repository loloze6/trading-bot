def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 2, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(allr), np.std(allr, ddof=1)) if len(allr) > 2 else (np.nan, np.nan)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            mx = c.rolling(30, min_periods=30).max()
            sd = c.pct_change().rolling(30, min_periods=20).std()
            gap = (c - mx) / mx / sd
            r30 = c / c.shift(30) - 1
            fa = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not fa.iloc[i] or np.isnan(gap.iloc[i]):
                        continue
                    ret = c.iloc[i + h] / c.iloc[i] - 1
                    m, s = drift[(coin, h)]
                    rows.append(dict(coin=coin, win=w, h=h, gap=gap.iloc[i], r30=r30.iloc[i],
                                     newhigh=gap.iloc[i] >= -1e-12,
                                     short_unusual=-(ret - m), strength=-(ret - m) / s))
    R = pd.DataFrame(rows)
    def summ(g):
        x = g["short_unusual"]
        n = len(x)
        return pd.Series(dict(n=n, mean=x.mean(),
                              t=x.mean() / (x.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan,
                              strength=g["strength"].mean()))
    out = {}
    R["zone"] = pd.cut(R["gap"], [-99, -3, -1, -1e-9, 1], labels=["far<-3", "mid-3to-1", "near-1to0", "at_high"])
    out["by_h_zone"] = R.groupby(["h", "zone"]).apply(summ)
    R["r30q"] = R.groupby("h")["r30"].transform(lambda x: pd.qcut(x, 3, labels=["r30low", "r30mid", "r30high"]))
    out["by_h_r30"] = R.groupby(["h", "r30q"]).apply(summ)
    out["by_coin_h3"] = R[R.h == 3].groupby("coin").apply(summ)
    out["by_win_h3"] = R[R.h == 3].groupby("win").apply(summ)
    return out
