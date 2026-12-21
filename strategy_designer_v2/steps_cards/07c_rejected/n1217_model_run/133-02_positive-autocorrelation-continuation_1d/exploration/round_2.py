def explore(data):
    import pandas as pd, numpy as np
    rows = []; pers = []
    for coin, wins in data["bars"].items():
        allr = [b["close"].astype(float).pct_change().dropna() for b in wins.values()]
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std(); m = r.rolling(60, min_periods=20).mean()
            z = (r - m) / sd
            ac = r.rolling(60, min_periods=40).corr(r.shift(1))
            fut_ac = ac.shift(-60)
            for i in range(0, len(b), 60):
                if pd.notna(ac.iloc[i]) and pd.notna(fut_ac.iloc[i]):
                    pers.append((ac.iloc[i], fut_ac.iloc[i]))
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"), "r": r, "z": z, "ac": ac,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "inreg": (b["regime"] == "trending")})
            for h in [1, 2, 3]:
                d[f"f{h}"] = c.shift(-h) / c - 1 - mu * h
            rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["z", "f1"])
    D = D[D["r"] != 0]

    def wt(df, h=1):
        df = df[df["pos"] % h == 0].dropna(subset=[f"f{h}"])
        x = -np.sign(df["z"]) * df[f"f{h}"]; wgt = df["z"].abs()
        mw = (x * wgt).sum() / wgt.sum()
        g = ((x - mw) * wgt).groupby(df["day"].values).sum()
        se = np.sqrt((g ** 2).sum()) / wgt.sum()
        return pd.Series({"n": len(x), "days": df["day"].nunique(), "rev_wmean_%": 100 * mw, "t_day": mw / se,
                          "rev_mean_%": 100 * x.mean(), "hit": (x > 0).mean()})
    out = {}
    p = np.array(pers)
    out["AC persistence 60d->next60d corr"] = float(np.corrcoef(p[:, 0], p[:, 1])[0, 1])
    out["AC persistence n"] = len(p)
    out["AC sign agree share"] = float((np.sign(p[:, 0]) == np.sign(p[:, 1])).mean())
    out["reversal all, h1"] = wt(D, 1)
    out["reversal all, h2"] = wt(D, 2)
    out["reversal all, h3"] = wt(D, 3)
    out["reversal by AC sign h1"] = D.groupby(D["ac"] > 0).apply(wt)
    D["zb"] = pd.qcut(D["z"].abs(), 4, labels=["q1", "q2", "q3", "q4"])
    out["reversal by |z| quartile h1"] = D.groupby("zb").apply(wt)
    out["reversal by side h1"] = D.groupby(np.sign(D["z"])).apply(wt)
    out["reversal by trend h1"] = D.groupby("trend").apply(wt)
    out["reversal by agit h1"] = D.groupby("agit").apply(wt)
    D["wg"] = pd.cut(D["win"].str[1:].astype(int), [0, 6, 12, 18], labels=["w1-6", "w7-12", "w13-18"])
    out["reversal by window group h1"] = D.groupby("wg").apply(wt)
    out["reversal by coin h1"] = D.groupby("coin").apply(wt)
    out["positive AC, by trend h1"] = D[D["ac"] > 0].groupby("trend").apply(wt)
    out["positive AC, by side h1"] = D[D["ac"] > 0].groupby(np.sign(D["z"])).apply(wt)
    return out
