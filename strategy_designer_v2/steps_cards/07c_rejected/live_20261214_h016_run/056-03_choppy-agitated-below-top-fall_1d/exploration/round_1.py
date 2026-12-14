def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [5, 10, 20]
    # coin drift per horizon over all windows (non-overlapping grid)
    drift = {}
    for coin, ws in bars.items():
        for h in hs:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi60 = c.rolling(60, min_periods=60).max()
            lo60 = c.rolling(60, min_periods=60).min()
            depth = c / hi60 - 1
            pos_rng = (c - lo60) / (hi60 - lo60)
            r20p = c / c.shift(20) - 1
            r60p = c / c.shift(60) - 1
            vol20 = np.log(c).diff().rolling(20).std()
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for h in hs:
                for i in range(0, n - h, h):
                    if not reg.iloc[i] or np.isnan(depth.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=str(df["timestamp"].iloc[i])[:10],
                                     year=str(df["timestamp"].iloc[i])[:4],
                                     depth=depth.iloc[i], pos=pos_rng.iloc[i], r20p=r20p.iloc[i],
                                     r60p=r60p.iloc[i], vol20=vol20.iloc[i],
                                     fr=fr, ex=fr - drift[(coin, h)]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex%": 100 * g.ex.mean(), "mean_tot%": 100 * g.fr.mean(),
                          "t_ex": g.ex.mean() / (g.ex.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan,
                          "share_down": (g.fr < 0).mean()})
    out["by_h"] = d.groupby("h").apply(summ)
    for var in ["depth", "pos", "r20p", "r60p", "vol20"]:
        res = []
        for h in hs:
            x = d[d.h == h].dropna(subset=[var])
            if len(x) < 10: continue
            rho, p = stats.spearmanr(x[var], x.ex)
            q = pd.qcut(x[var], 3, labels=["lo", "mid", "hi"])
            m = x.groupby(q).ex.mean() * 100
            res.append(dict(h=h, n=len(x), spearman=rho, p=p, lo=m.get("lo"), mid=m.get("mid"), hi=m.get("hi")))
        out["grade_" + var] = pd.DataFrame(res)
    d20 = d[d.h == 10]
    out["by_coin_h10"] = d20.groupby("coin").apply(summ)
    out["by_year_h10"] = d20.groupby("year").apply(summ)
    d5 = d[d.h == 5]
    out["by_year_h5"] = d5.groupby("year").apply(summ)
    return out
