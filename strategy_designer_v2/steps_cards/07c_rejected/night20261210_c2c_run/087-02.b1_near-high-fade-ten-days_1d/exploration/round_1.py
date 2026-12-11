def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3, 5, 10, 20]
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
            r1 = c / c.shift(1) - 1
            r5p = c / c.shift(5) - 1
            fa = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not fa.iloc[i] or np.isnan(gap.iloc[i]):
                        continue
                    ret = c.iloc[i + h] / c.iloc[i] - 1
                    m, s = drift[(coin, h)]
                    rows.append(dict(coin=coin, win=w, h=h, gap=gap.iloc[i], r1=r1.iloc[i], r5p=r5p.iloc[i],
                                     yr=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     short_unusual=-(ret - m), short_total=-ret, strength=-(ret - m) / s))
    R = pd.DataFrame(rows)
    out = {}
    R["gapq"] = R.groupby("h")["gap"].transform(lambda x: pd.qcut(x, 5, labels=["q1far", "q2", "q3", "q4", "q5near"]))
    def summ(g):
        x = g["short_unusual"]
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                              strength=g["strength"].mean(), gapmean=g["gap"].mean()))
    out["by_h_gapquintile"] = R.groupby(["h", "gapq"]).apply(summ)
    for h in [5, 10]:
        Rh = R[R.h == h]
        out[f"corr_gap_shortunusual_h{h}"] = str(stats.spearmanr(Rh["gap"], Rh["short_unusual"]))
        near = Rh[Rh.gap >= -1]
        out[f"near_by_coin_h{h}"] = near.groupby("coin").apply(summ)
        out[f"near_by_year_h{h}"] = near.groupby("yr").apply(summ)
        near = near.assign(upday=np.where(near.r1 > 0, "up", "down"))
        out[f"near_by_upday_h{h}"] = near.groupby("upday").apply(summ)
        Rh = Rh.assign(r5q=pd.qcut(Rh["r5p"], 4, labels=["fall5", "b", "c", "rise5"]))
        out[f"all_by_prior5d_h{h}"] = Rh.groupby("r5q").apply(summ)
        out[f"gap_x_prior5_h{h}"] = Rh.assign(nearflag=np.where(Rh.gap >= -1, "near", "far")).groupby(["nearflag", "r5q"]).apply(summ)
    out["all_regime_cases_by_h"] = R.groupby("h").apply(summ)
    return out
