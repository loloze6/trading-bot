def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            vsum = v.rolling(24).sum()
            top2 = v.rolling(24).apply(lambda x: np.sort(x)[-2:].sum(), raw=True)
            share = top2 / vsum
            # relative total volume: 24h vol vs its 30-day mean of 24h sums
            relvol = vsum / vsum.rolling(720, min_periods=240).mean()
            for h in (12, 24, 48, 96, 168):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "win": w, "h": h, "r24": r24.iloc[idx].values,
                                  "share": share.iloc[idx].values, "relvol": relvol.iloc[idx].values,
                                  "fwd": fwd.iloc[idx].values,
                                  "day": pd.to_datetime(b["timestamp"].iloc[idx]).dt.floor("D").values,
                                  "year": pd.to_datetime(b["timestamp"].iloc[idx]).dt.year.values,
                                  "trend": b["regime_trend"].iloc[idx].values,
                                  "agit": b["regime_agitation"].iloc[idx].values})
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["r24", "share", "fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]

    def pooled(g, col="ex"):
        s = g.groupby("day")[col].sum()
        n = len(s)
        m = g[col].mean()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": len(g), "days": n, "mean%": 100 * m, "t": t})

    # 1: falls vs rises by share tercile, per horizon
    df["side"] = np.where(df["r24"] < 0, "fall", "rise")
    df["shq"] = df.groupby("h")["share"].transform(lambda x: pd.qcut(x, 3, labels=["lo", "mid", "hi"]))
    t1 = df.groupby(["h", "side", "shq"], observed=True).apply(pooled).round(3)
    out["by_h_side_share"] = t1
    # 2: size of move: |r24| quintile x share (h=48)
    d48 = df[df.h == 48].copy()
    d48["mq"] = pd.qcut(d48["r24"], 5, labels=["bigfall", "fall", "flat", "rise", "bigrise"])
    out["h48_move_x_share"] = d48.groupby(["mq", "shq"], observed=True).apply(pooled).round(3)
    # 3: regressions of signed excess per horizon
    reg = {}
    for h, g in df.groupby("h"):
        g = g.dropna(subset=["relvol"])
        X = pd.DataFrame({"r24": (g.r24 - g.r24.mean()) / g.r24.std(),
                          "share": (g.share - g.share.mean()) / g.share.std(),
                          "relvol": (g.relvol - g.relvol.mean()) / g.relvol.std()})
        X["r24xshare"] = X.r24 * X.share
        X["r24xrelvol"] = X.r24 * X.relvol
        X.insert(0, "c", 1.0)
        y = g["ex"].values
        beta, *_ = np.linalg.lstsq(X.values, y, rcond=None)
        res = y - X.values @ beta
        cov = np.linalg.inv(X.values.T @ X.values) * res.var() * len(y) / (len(y) - X.shape[1])
        reg[h] = pd.Series(beta / np.sqrt(np.diag(cov)), index=X.columns)
    out["regression_t_by_h"] = pd.DataFrame(reg).round(2)
    # 4: fall & hi share by trend regime, h=48
    f = d48[(d48.side == "fall") & (d48.shq == "hi")]
    out["h48_fall_hishare_by_trend"] = f.groupby("trend").apply(pooled).round(3)
    out["h48_fall_hishare_by_agit"] = f.groupby("agit").apply(pooled).round(3)
    out["h48_fall_hishare_by_coin"] = f.groupby("coin").apply(pooled).round(3)
    out["h48_rise_hishare_by_trend"] = d48[(d48.side == "rise") & (d48.shq == "hi")].groupby("trend").apply(pooled).round(3)
    out["share_terciles_cut"] = d48.groupby("shq", observed=True)["share"].agg(["min", "max", "mean"]).round(3)
    return out
