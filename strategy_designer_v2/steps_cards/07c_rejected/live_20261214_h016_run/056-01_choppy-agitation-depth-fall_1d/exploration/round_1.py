def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            allr = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(allr) if allr else np.nan, np.std(allr) if allr else np.nan)
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            lr = np.log(c).diff()
            past10 = c / c.shift(10) - 1
            past20 = c / c.shift(20) - 1
            past40 = c / c.shift(40) - 1
            sw = lr.rolling(30).std() / lr.rolling(180, min_periods=120).std() - 1
            ca = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            ts = pd.to_datetime(df["timestamp"])
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not ca.iloc[i]:
                        continue
                    f = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                     fwd=f, ex=f - drift[(coin, h)][0], p10=past10.iloc[i], p20=past20.iloc[i],
                                     p40=past40.iloc[i], sw=sw.iloc[i], fc=df["forecast"].iloc[i]))
    r = pd.DataFrame(rows)
    out = {}
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        t = m / (g["ex"].std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series(dict(n=n, days=g["day"].nunique(), mean_fwd=g["fwd"].mean(), mean_ex=m, t_ex=t,
                              share_down=(g["fwd"] < 0).mean()))
    out["by_h"] = r.groupby("h").apply(summ)
    for v in ["p10", "p20", "p40", "sw"]:
        rr = r.dropna(subset=[v]).copy()
        res = []
        for h in H:
            g = rr[rr.h == h].copy()
            if len(g) < 8: continue
            g["q"] = pd.qcut(g[v], 3, labels=["lo", "mid", "hi"])
            s = g.groupby("q").apply(summ)
            s["h"] = h
            sl = stats.linregress(g[v], g["ex"])
            s["slope"] = sl.slope; s["slope_t"] = sl.slope / sl.stderr
            s["corr"] = sl.rvalue
            res.append(s.reset_index())
        out["by_" + v] = pd.concat(res)
    out["by_coin_h20"] = r[r.h == 20].groupby("coin").apply(summ)
    out["by_coin_h10"] = r[r.h == 10].groupby("coin").apply(summ)
    out["by_year_h20"] = r[r.h == 20].groupby("year").apply(summ)
    out["by_year_h10"] = r[r.h == 10].groupby("year").apply(summ)
    out["by_window_h20"] = r[r.h == 20].groupby("w").apply(summ)
    return out
