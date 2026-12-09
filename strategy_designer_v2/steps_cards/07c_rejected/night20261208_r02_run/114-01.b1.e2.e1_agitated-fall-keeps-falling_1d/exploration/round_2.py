def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            lr = np.diff(np.log(c), prepend=np.nan)
            n = len(c)
            for h in (7, 14, 28):
                for t in range(0, n - h, h):
                    if t < 28:
                        continue
                    fwd = c[t + h] / c[t] - 1
                    past = c[t] / c[t - 28] - 1
                    s = np.nansum(np.abs(lr[t - 27:t + 1]))
                    er = abs(np.log(c[t] / c[t - 28])) / s if s > 0 else np.nan
                    vol = np.nanstd(lr[t - 27:t + 1])
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[t])[:10],
                                     year=str(b["timestamp"].iloc[t])[:4], fwd=fwd, past=past, er=er,
                                     vol=vol, ag=b["regime_agitation"].iloc[t], tr=b["regime_trend"].iloc[t]))
    df = pd.DataFrame(rows)
    # drift from all grid samples per coin and h (approx: same samples)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    d = df.dropna(subset=["past", "er"]).copy()
    d["z"] = d["past"] / (d["vol"] * np.sqrt(28))

    def tday(g, col):
        s = g.groupby("day")[col].sum()
        m = g[col].mean()
        se = s.std(ddof=1) / len(g) * np.sqrt(len(s)) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean=m, t=m / se if se else np.nan))

    out = {}
    ar = d[(d.ag == "agitated") & (d.past > 0)].copy()
    ar["zh"] = ar.groupby("h")["z"].transform(lambda x: pd.qcut(x, 2, labels=["smaller", "larger"]))
    out["agitated rise: ex by h, size half"] = ar.groupby(["h", "zh"]).apply(lambda g: tday(g, "ex")).round(4)
    ar["erh"] = ar.groupby("h")["er"].transform(lambda x: pd.qcut(x, 2, labels=["jumpy", "smooth"]))
    out["agitated rise: ex by h, smoothness half"] = ar.groupby(["h", "erh"]).apply(lambda g: tday(g, "ex")).round(4)
    out["agitated rise h14: ex by coin"] = ar[ar.h == 14].groupby("coin").apply(lambda g: tday(g, "ex")).round(4)
    out["agitated rise h14: ex by year"] = ar[ar.h == 14].groupby("year").apply(lambda g: tday(g, "ex")).round(4)
    out["agitated rise h28: ex by trend"] = ar[ar.h == 28].groupby("tr").apply(lambda g: tday(g, "ex")).round(4)
    sp = {}
    for h in (7, 14, 28):
        g = ar[ar.h == h]
        sp[(h, "z")] = round(stats.spearmanr(g["z"], g["ex"]).correlation, 4)
        g2 = d[(d.ag == "agitated") & (d.h == h)]
        sp[(h, "all agitated z")] = round(stats.spearmanr(g2["z"], g2["ex"]).correlation, 4)
    out["spearman agitated"] = pd.Series(sp)
    af = d[(d.ag == "agitated") & (d.past < 0)].copy()
    af["zh"] = af.groupby("h")["z"].transform(lambda x: pd.qcut(x, 2, labels=["deeper", "shallower"]))
    out["agitated fall: ex by h, depth half"] = af.groupby(["h", "zh"]).apply(lambda g: tday(g, "ex")).round(4)
    out["agitated fall h28: ex by trend"] = af[af.h == 28].groupby("tr").apply(lambda g: tday(g, "ex")).round(4)
    return out
