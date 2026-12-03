def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    hold = {}
    for coin, wins in data["bars"].items():
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            hold[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs) if rs else np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"]) / b["close"]
            prior5 = rng.shift(1).rolling(5).mean()
            prior20 = rng.shift(1).rolling(20).mean()
            x5 = rng / prior5
            x20 = rng / prior20
            ret1 = b["close"].pct_change()
            dirn = np.sign(b["close"] - b["open"])
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            c = b["close"].values
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    if not reg.iloc[i] or np.isnan(x5.iloc[i]):
                        continue
                    fr = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].normalize(),
                                     year=ts.iloc[i].year, x5=x5.iloc[i], x20=x20.iloc[i],
                                     dirn=dirn.iloc[i], r1=ret1.iloc[i],
                                     ex=fr - hold[(coin, h)][0], tot=fr,
                                     fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    def tstat(s):
        s = s.dropna()
        return pd.Series({"n": len(s), "mean%": s.mean() * 100,
                          "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    # quintiles of x5 per horizon
    df["q5"] = df.groupby("h")["x5"].transform(lambda s: pd.qcut(s, 5, labels=False))
    df["q20"] = df.groupby("h")["x20"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["excess by x5 quintile x horizon"] = df.groupby(["h", "q5"])["ex"].apply(tstat).unstack()
    out["excess by x20 quintile x horizon"] = df.groupby(["h", "q20"])["ex"].apply(tstat).unstack()
    d5 = df[df.h == 5]
    d5 = d5.assign(wide=(d5.q5 >= 3))
    out["h5 by wide x day direction"] = d5.groupby(["wide", "dirn"])["ex"].apply(tstat).unstack()
    out["h5 by coin wide vs narrow"] = d5.groupby(["coin", "wide"])["ex"].mean().unstack() * 100
    out["h5 by year wide vs narrow"] = d5.groupby(["year", "wide"])["ex"].mean().unstack() * 100
    # 1-day return quintile in regime
    df["qr"] = df.groupby("h")["r1"].transform(lambda s: pd.qcut(s, 5, labels=False))
    out["excess by 1d return quintile x horizon"] = df.groupby(["h", "qr"])["ex"].apply(tstat).unstack()
    # correlations
    cor = []
    for h in (1, 3, 5, 10):
        s = df[df.h == h].dropna(subset=["x5", "x20", "r1"])
        r5 = stats.spearmanr(s.x5, s.ex); r20 = stats.spearmanr(s.x20, s.ex); rr = stats.spearmanr(s.r1, s.ex)
        cor.append(dict(h=h, n=len(s), rho_x5=r5[0], p_x5=r5[1], rho_x20=r20[0], p_x20=r20[1], rho_r1=rr[0], p_r1=rr[1]))
    out["spearman vs excess"] = pd.DataFrame(cor)
    out["holding mean by h (all coins, %)"] = pd.Series({h: np.nanmean([hold[(c, h)][0] for c in data["bars"]]) * 100 for h in (1,3,5,10)})
    return out
