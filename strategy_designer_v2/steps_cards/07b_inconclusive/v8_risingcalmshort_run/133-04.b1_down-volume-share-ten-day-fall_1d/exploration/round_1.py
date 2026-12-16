def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 3, 5, 10, 20]
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr.extend(list(c[idx + h] / c[idx] - 1))
            coinmean[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            down = (c < c.shift(1)).astype(float)
            dv = (v * down).rolling(10).sum(); tv = v.rolling(10).sum()
            share = dv / tv
            ret10 = c / c.shift(10) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fabs = b["forecast"].abs()
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if pd.isna(fwd.iloc[i]) or pd.isna(share.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, rc=bool(rc.iloc[i]), up10=bool(ret10.iloc[i] > 0),
                                     share=share.iloc[i], fabs=fabs.iloc[i], fc=b["forecast"].iloc[i],
                                     ex=fwd.iloc[i] - coinmean[(coin, h)], tot=fwd.iloc[i],
                                     day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    def reg(d, x="share"):
        if len(d) < 8:
            return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan, mean_ex=np.nan))
        r = stats.linregress(d[x], d["ex"])
        return pd.Series(dict(n=len(d), slope=r.slope, t=r.slope / r.stderr, mean_ex=d["ex"].mean(),
                              t_mean=d["ex"].mean() / (d["ex"].std() / np.sqrt(len(d)))))
    sit = df[df.rc & df.up10]
    out["by_horizon_situation_share"] = sit.groupby("h").apply(reg)
    out["by_horizon_rc_all_share"] = df[df.rc].groupby("h").apply(reg)
    out["by_horizon_all_bars_share"] = df.groupby("h").apply(reg)
    out["by_horizon_rc_down10"] = df[df.rc & ~df.up10].groupby("h").apply(reg)
    s10 = sit[sit.h == 10].copy()
    out["h10_by_coin"] = s10.groupby("coin").apply(reg)
    s10["year"] = s10["day"].str[:4]
    out["h10_by_year"] = s10.groupby("year").apply(reg)
    s10["q"] = pd.qcut(s10["share"], 4, labels=False, duplicates="drop")
    out["h10_by_share_quartile"] = s10.groupby("q").agg(n=("ex", "size"), share=("share", "mean"),
                                                         mean_ex=("ex", "mean"), mean_tot=("tot", "mean"))
    s5 = sit[sit.h == 5].copy()
    s5["q"] = pd.qcut(s5["share"], 4, labels=False, duplicates="drop")
    out["h5_by_share_quartile"] = s5.groupby("q").agg(n=("ex", "size"), share=("share", "mean"),
                                                       mean_ex=("ex", "mean"))
    out["h10_situation_fabs"] = reg(s10[s10.fc < 0], "fabs")
    return out
