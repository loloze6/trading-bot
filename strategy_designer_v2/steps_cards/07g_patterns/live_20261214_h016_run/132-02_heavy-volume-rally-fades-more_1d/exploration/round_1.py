def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift[coin] = (np.mean(allr), np.std(allr)) if allr else (np.nan, np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            vr = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (b["close"] - b["low"]) / rng
            rng_z = (rng / c) / (r.abs().rolling(20).mean())
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            pos20 = (c - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min())
            fwd = c.shift(-H) / c - 1
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            wd = pd.to_datetime(b["timestamp"]).dt.weekday
            for i in range(0, len(b) - H, H):
                if not reg.iloc[i]:
                    continue
                rows.append(dict(coin=coin, win=w, z=z.iloc[i], vr=vr.iloc[i], clv=clv.iloc[i],
                                 rngz=rng_z.iloc[i], r5z=r5.iloc[i] / (sd.iloc[i] * np.sqrt(5)) if sd.iloc[i] else np.nan,
                                 r20z=r20.iloc[i] / (sd.iloc[i] * np.sqrt(20)) if sd.iloc[i] else np.nan,
                                 pos20=pos20.iloc[i], wd=wd.iloc[i],
                                 un=-(fwd.iloc[i] - drift[coin][0]), tot=-fwd.iloc[i],
                                 s=-(fwd.iloc[i] - drift[coin][0]) / drift[coin][1]))
    d = pd.DataFrame(rows).dropna(subset=["un"])
    def summ(g):
        n = len(g); m = g["un"].mean(); se = g["un"].std(ddof=1) / np.sqrt(n) if n > 1 else np.nan
        return pd.Series(dict(n=n, short_unusual=m, t=m / se if se else np.nan, short_total=g["tot"].mean(), strength=g["s"].mean()))
    out = {}
    out["all regime cells"] = summ(d)
    for col, q in [("z", 5), ("vr", 4), ("clv", 4), ("rngz", 4), ("r5z", 5), ("r20z", 5), ("pos20", 5)]:
        dd = d.dropna(subset=[col])
        out["by " + col] = dd.groupby(pd.qcut(dd[col], q, duplicates="drop")).apply(summ)
    out["by weekday"] = d.groupby("wd").apply(summ)
    out["by window"] = d.groupby("win").apply(summ)
    out["by coin"] = d.groupby("coin").apply(summ)
    dd = d.dropna(subset=["r20z", "pos20", "clv", "z"])
    out["spearman with short_unusual"] = pd.Series({c: stats.spearmanr(dd[c], dd["un"])[0] for c in ["z", "vr", "clv", "rngz", "r5z", "r20z", "pos20"] if c in dd})
    return out
