import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10, 20]
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            hi = c.rolling(14, min_periods=14).max()
            lo = c.rolling(14, min_periods=14).min()
            sd = r1.rolling(30, min_periods=30).std()
            depth = (c - hi) / hi / sd
            up_from_low = (c - lo) / lo / sd
            ret14 = (c / c.shift(14) - 1) / (sd * np.sqrt(14))
            ret3 = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            fc = df["forecast"]
            reg = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")
            year = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not reg.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, i=i, year=year.iloc[i],
                                     depth=depth.iloc[i], fc=fc.iloc[i], upl=up_from_low.iloc[i],
                                     r14=ret14.iloc[i], r3=ret3.iloc[i], fr=fr,
                                     ex=fr - coin_mean[(coin, h)], ts=df["timestamp"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["depth", "fr"])
    out = {}
    # by horizon: depth quintiles, mean excess
    d["dq"] = d.groupby("h")["depth"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    piv = d.pivot_table(index="dq", columns="h", values="ex", aggfunc="mean")
    out["mean excess return by depth quintile (0 deepest) x horizon"] = piv.round(4)
    out["counts by quintile x horizon"] = d.pivot_table(index="dq", columns="h", values="ex", aggfunc="count")
    # correlation of depth with excess return per horizon (spearman) and day-clustered slope sign
    res = []
    for h in H:
        x = d[d.h == h]
        for var in ["depth", "upl", "r14", "r3"]:
            xx = x.dropna(subset=[var])
            rho, p = stats.spearmanr(xx[var], xx["ex"])
            res.append(dict(h=h, var=var, n=len(xx), rho=round(rho, 3), p=round(p, 3)))
    out["spearman var vs excess return"] = pd.DataFrame(res)
    # raw mean returns and t per horizon (short side would want negative)
    agg = d.groupby("h").agg(n=("fr", "size"), mean_fr=("fr", "mean"), mean_ex=("ex", "mean"))
    agg["t_ex"] = d.groupby("h")["ex"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
    out["all falling-calm grid cases"] = agg.round(4)
    x5 = d[d.h == 5]
    out["h5 by coin"] = x5.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
        rho=("ex", lambda s: stats.spearmanr(x5.loc[s.index, "depth"], s)[0])).round(4)
    out["h5 by year"] = x5.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
        rho=("ex", lambda s: stats.spearmanr(x5.loc[s.index, "depth"], s)[0] if len(s) > 5 else np.nan)).round(4)
    x10 = d[d.h == 10].copy()
    x10["uq"] = pd.qcut(x10["upl"].rank(method="first"), 5, labels=False)
    x10["rq"] = pd.qcut(x10["r14"].rank(method="first"), 5, labels=False)
    out["h10 excess by up-from-14d-low quintile (0 nearest low)"] = x10.groupby("uq")["ex"].agg(["count", "mean"]).round(4)
    out["h10 excess by 14d scaled return quintile (0 most down)"] = x10.groupby("rq")["ex"].agg(["count", "mean"]).round(4)
    return out
