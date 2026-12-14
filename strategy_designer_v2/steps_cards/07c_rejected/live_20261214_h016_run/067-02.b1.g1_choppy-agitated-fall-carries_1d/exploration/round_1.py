def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    horizons = [3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in horizons:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            r20 = c / c.shift(20) - 1
            sd = r1.rolling(20).std()
            z = r20 / (sd * np.sqrt(20))
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            year = pd.to_datetime(df["timestamp"]).dt.year
            for h in horizons:
                idx = np.arange(0, len(c) - h, h)
                fwd = (c.shift(-h) / c - 1).values
                for i in idx:
                    if reg.iloc[i] and not np.isnan(z.iloc[i]):
                        rows.append(dict(coin=coin, w=w, h=h, z=z.iloc[i], fwd=fwd[i],
                                         ex=fwd[i] - drift[(coin, h)], year=year.iloc[i],
                                         ts=df["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        x = g["ex"]
        return pd.Series(dict(n=len(x), mean_ex=x.mean(), mean_fwd=g["fwd"].mean(),
                              t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                              share_up=(g["fwd"] > 0).mean()))
    d["zq"] = d.groupby("h")["z"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["by_h_zquintile"] = d.groupby(["h", "zq"]).apply(summ)
    out["corr_z_ex_by_h"] = d.groupby("h").apply(lambda g: pd.Series(dict(
        n=len(g), spearman=stats.spearmanr(g["z"], g["ex"])[0], p=stats.spearmanr(g["z"], g["ex"])[1])))
    d10 = d[d.h == 10]
    d10s = d10.assign(side=np.where(d10.z < 0, "fell", "rose"))
    out["h10_side_coin"] = d10s.groupby(["side", "coin"]).apply(summ)
    out["h10_side_year"] = d10s.groupby(["side", "year"]).apply(summ)
    d5 = d[d.h == 5].assign(side=lambda g: np.where(g.z < 0, "fell", "rose"))
    out["h5_side_year"] = d5.groupby(["side", "year"]).apply(summ)
    # graded short signal: product -z (for z<0)
    for h in horizons:
        g = d[(d.h == h) & (d.z < 0)]
        prod = -g["ex"] * (-g["z"])  # short gain x stretch
        out[f"short_prod_h{h}"] = f"n={len(g)} mean={prod.mean():.4f} t={prod.mean()/(prod.std()/np.sqrt(len(g))):.2f}"
    return out
