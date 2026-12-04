def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append((c / c.shift(1) - 1).dropna())
        mu = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c / c.shift(1) - 1
            mad = r1.abs().rolling(20, min_periods=15).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "s1": r1 / mad,
                "s3": (c / c.shift(3) - 1) / mad,
                "s10": (c / c.shift(10) - 1) / mad,
                "rng": (h - l) / c / mad,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "prev_s1": (r1 / mad).shift(1),
                "nr1": c.shift(-1) / c - 1 - mu,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "reg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
            })
            v90 = r1.rolling(90, min_periods=60).std()
            d["volrank"] = v90 / v90.rolling(365, min_periods=120).median()
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["reg"]].dropna(subset=["s1", "nr1"]).copy()
    def g(df, key, col="nr1"):
        out = df.groupby(key, observed=True)[col].agg(["count", "mean", "std"])
        out["t"] = out["mean"] / (out["std"] / np.sqrt(out["count"]))
        out["mean"] *= 100
        return out[["count", "mean", "t"]].round(3)
    def q(s, n):
        return pd.qcut(s.rank(method="first"), n, labels=False)
    res = {}
    def safe(name, f):
        try:
            res[name] = f()
        except Exception as e:
            res[name] = "err: " + str(e)[:80]
    res["n_regime_bars"] = len(R)
    R["s1b"] = pd.cut(R["s1"], [-99, -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, 99])
    safe("next1 by s1 bucket", lambda: g(R, "s1b"))
    dn = R[R["s1"] < 0].copy()
    dn["clvb"] = pd.cut(dn["clv"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
    safe("down next1 by clv", lambda: g(dn, "clvb"))
    for k in ["s3", "s10", "rng", "volrank", "prev_s1"]:
        safe("down next1 by %s quint" % k, lambda k=k: g(dn.dropna(subset=[k]).assign(qq=lambda x: q(x[k], 5)), "qq"))
    deep = dn[dn["s1"] < -1].copy()
    safe("deep(s1<-1) next1 by s10 tercile", lambda: g(deep.dropna(subset=["s10"]).assign(qq=lambda x: q(x["s10"], 3)), "qq"))
    safe("deep next1 by clv tercile", lambda: g(deep.dropna(subset=["clv"]).assign(qq=lambda x: q(x["clv"], 3)), "qq"))
    safe("deep next1 by volrank tercile", lambda: g(deep.dropna(subset=["volrank"]).assign(qq=lambda x: q(x["volrank"], 3)), "qq"))
    safe("deep next1 by year", lambda: g(deep, "yr"))
    safe("deep next1 by coin", lambda: g(deep, "coin"))
    safe("deep next1 by weekday", lambda: g(deep, "wd"))
    up = R[R["s1"] > 0].copy()
    safe("up next1 by s10 quint", lambda: g(up.dropna(subset=["s10"]).assign(qq=lambda x: q(x["s10"], 5)), "qq"))
    safe("all regime next1 by weekday", lambda: g(R, "wd"))
    safe("regime next1 by coin", lambda: g(R, "coin"))
    # held positions: next-day by forecast quintile
    P = R[R["fc"] > 0].copy()
    safe("fc>0 next1 by fc quint", lambda: g(P.assign(qq=lambda x: q(x["fc"], 5)), "qq"))
    # book days
    bd = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bd.append(dd.assign(coin=coin, win=w))
    B = pd.concat(bd, ignore_index=True)
    B = B.dropna(subset=["book_return"])
    B = B[B["book_return"] != 0]
    safe("book nonzero coin-days", lambda: pd.Series({"n": len(B), "mean_bps": B["book_return"].mean() * 1e4,
        "top5pct_share_of_sum": B["book_return"].nlargest(max(1, len(B)//20)).sum() / B["book_return"].sum(),
        "bottom5pct_sum_over_total": B["book_return"].nsmallest(max(1, len(B)//20)).sum() / B["book_return"].sum()}).round(3))
    return res
