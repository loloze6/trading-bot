def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        hm = {}
        for h in (3, 5, 10):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            hm[h] = np.mean(rs)
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; hi = df["high"].values; lo = df["low"].values
            n = len(df)
            rng = pd.Series(hi - lo)
            m20 = rng.rolling(20).mean()
            r3d = (pd.Series(hi).rolling(3).max() - pd.Series(lo).rolling(3).min())
            ratio = r3d / m20
            r1 = rng / m20
            maxday = rng.rolling(3).max() / m20
            spread = r3d / rng.rolling(3).max()   # how much the stretch spans several days
            ret3 = pd.Series(c).pct_change(3)
            for i in range(0, n, 5):
                rec = dict(coin=coin, w=w, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                           fc=df["forecast"].iloc[i], ratio=ratio.iloc[i], r1=r1.iloc[i],
                           maxday=maxday.iloc[i], spread=spread.iloc[i], ret3=ret3.iloc[i],
                           reg=str(df["regime_trend"].iloc[i]) + "_" + str(df["regime_agitation"].iloc[i]))
                for h in (3, 5, 10):
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 - hm[h] if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    a = d[(d.reg == "rising_agitated") & (d.ret3 > 0)].dropna(subset=["ratio", "r1", "spread", "f5"]).copy()
    out = {}
    def ols(s, xs, y="f5"):
        s = s.dropna(subset=xs + [y])
        X = np.column_stack([np.ones(len(s))] + [s[x] for x in xs])
        b, *_ = np.linalg.lstsq(X, s[y], rcond=None)
        e = s[y] - X @ b; sig2 = (e ** 2).sum() / (len(s) - X.shape[1])
        se = np.sqrt(np.diag(sig2 * np.linalg.inv(X.T @ X)))
        return pd.DataFrame(dict(coef=b, t=b / se, n=len(s)), index=["const"] + xs)
    out["f5 ~ ratio + r1"] = ols(a, ["ratio", "r1"])
    out["f5 ~ ratio + maxday"] = ols(a, ["ratio", "maxday"])
    out["f5 ~ spread"] = ols(a, ["spread"])
    out["f10 ~ spread"] = ols(a, ["spread"], "f10")
    out["f3 ~ spread"] = ols(a, ["spread"], "f3")
    a["q"] = pd.qcut(a.spread.rank(method="first"), 4, labels=False)
    out["spread quartiles"] = a.groupby("q").agg(n=("f5", "count"), spread=("spread", "mean"), ratio=("ratio", "mean"),
                                                 f5=("f5", "mean"), f10=("f10", "mean"))
    a["rq"] = pd.qcut(a.r1.rank(method="first"), 4, labels=False)
    out["latest-day range quartiles"] = a.groupby("rq").agg(n=("f5", "count"), r1=("r1", "mean"), f5=("f5", "mean"))
    def sl(s):
        s = s.dropna(subset=["spread", "f5"])
        if len(s) < 8: return pd.Series(dict(n=len(s)))
        r = stats.linregress(s.spread, s.f5)
        return pd.Series(dict(n=len(s), slope=r.slope, t=r.slope / r.stderr))
    out["spread slope by coin"] = a.groupby("coin").apply(sl)
    out["spread slope by year"] = a.groupby("year").apply(sl)
    return out
