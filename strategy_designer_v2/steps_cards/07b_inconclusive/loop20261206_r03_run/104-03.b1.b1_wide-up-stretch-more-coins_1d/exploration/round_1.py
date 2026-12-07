def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hold = {}
    for coin, ws in bars.items():
        # holding mean per horizon over all windows (grid)
        for h in (1, 3, 5, 10):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            hold[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; hi = df["high"].values; lo = df["low"].values
            n = len(df)
            rng = pd.Series(hi - lo)
            mean20 = rng.rolling(20).mean().values
            hh = pd.Series(hi).rolling(3).max().values
            ll = pd.Series(lo).rolling(3).min().values
            ratio = (hh - ll) / mean20
            r3 = pd.Series(c).pct_change(3).values
            vol = pd.Series(c).pct_change().rolling(20).std().values
            for i in range(0, n, 5):
                rec = dict(coin=coin, w=w, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                           ratio=ratio[i], r3=r3[i], fc=df["forecast"].iloc[i],
                           reg=str(df["regime_trend"].iloc[i]) + "_" + str(df["regime_agitation"].iloc[i]),
                           vol=vol[i])
                for h in (1, 3, 5, 10):
                    rec[f"f{h}"] = (c[i + h] / c[i] - 1 - hold[(coin, h)]) if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    ra = d[d.reg == "rising_agitated"].dropna(subset=["ratio", "r3"])
    out = {}
    def slope(sub, y, x="ratio"):
        s = sub.dropna(subset=[y, x])
        if len(s) < 10: return pd.Series(dict(n=len(s)))
        r = stats.linregress(s[x], s[y])
        return pd.Series(dict(n=len(s), slope=r.slope, t=r.slope / r.stderr, mean=s[y].mean()))
    up = ra[ra.r3 > 0]; dn = ra[ra.r3 <= 0]
    out["up3 slope ratio vs horizon"] = pd.DataFrame({f"f{h}": slope(up, f"f{h}") for h in (1, 3, 5, 10)}).T
    out["down3 slope ratio vs horizon"] = pd.DataFrame({f"f{h}": slope(dn, f"f{h}") for h in (1, 3, 5, 10)}).T
    out["all RA slope (both sides)"] = pd.DataFrame({f"f{h}": slope(ra, f"f{h}") for h in (1, 3, 5, 10)}).T
    up = up.copy(); up["q"] = pd.qcut(up.ratio, 5, labels=False)
    out["up3 f5 by ratio quintile"] = up.groupby("q").agg(n=("f5", "count"), ratio=("ratio", "mean"), f5=("f5", "mean"), f10=("f10", "mean"))
    out["up3 f5 slope by coin"] = up.groupby("coin").apply(lambda s: slope(s, "f5"))
    out["up3 f5 slope by year"] = up.groupby("year").apply(lambda s: slope(s, "f5"))
    up["r3q"] = pd.qcut(up.r3, 3, labels=False)
    out["up3 f5 slope by r3 tercile"] = up.groupby("r3q").apply(lambda s: slope(s, "f5"))
    # ratio controlling for r3 magnitude: f5 on ratio and r3
    s = up.dropna(subset=["f5"])
    X = np.column_stack([np.ones(len(s)), s.ratio, s.r3])
    b, res, *_ = np.linalg.lstsq(X, s.f5, rcond=None)
    e = s.f5 - X @ b; sig2 = (e ** 2).sum() / (len(s) - 3)
    se = np.sqrt(np.diag(sig2 * np.linalg.inv(X.T @ X)))
    out["up3 f5 on ratio + r3"] = pd.DataFrame(dict(coef=b, t=b / se), index=["const", "ratio", "r3"])
    # other regimes, up3
    out["up3 f5 slope by regime"] = d[d.r3 > 0].dropna(subset=["ratio"]).groupby("reg").apply(lambda s: slope(s, "f5"))
    return out
