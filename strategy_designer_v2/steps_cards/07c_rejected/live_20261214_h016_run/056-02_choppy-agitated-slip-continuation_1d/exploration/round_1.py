def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin in bars:
        for h in [5, 10, 20]:
            rs = []
            for w, b in bars[coin].items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs, ddof=1) if len(rs) > 1 else np.nan)
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            c = b["close"]
            p20 = c / c.shift(20) - 1
            p5 = c / c.shift(5) - 1
            hi20 = c.rolling(20).max(); lo20 = c.rolling(20).min()
            pos = (c - lo20) / (hi20 - lo20)
            r1 = c.pct_change()
            vol10 = r1.rolling(10).std(); vol60 = r1.rolling(60, min_periods=30).std()
            vr = vol10 / vol60
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in [5, 10, 20]:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not reg.iloc[i]:
                        continue
                    f = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, yr=yr.iloc[i], day=str(b["timestamp"].iloc[i])[:10],
                                     p20=p20.iloc[i], p5=p5.iloc[i], pos=pos.iloc[i], vr=vr.iloc[i],
                                     fwd=f, unus=f - drift[(coin, h)][0], usual=drift[(coin, h)][1]))
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        x = g["unus"].dropna()
        return pd.Series(dict(n=len(x), mean_unus=x.mean(), mean_tot=g["fwd"].mean(),
                              t=x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                              share_up=(g["fwd"] > 0).mean()))
    out["all_by_h"] = df.groupby("h").apply(summ)
    df["p20s"] = np.where(df["p20"] < 0, "down20", "up20")
    out["by_h_p20sign"] = df.dropna(subset=["p20"]).groupby(["h", "p20s"]).apply(summ)
    d = df.dropna(subset=["p20"]).copy()
    d["q"] = d.groupby("h")["p20"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["by_h_p20quart"] = d.groupby(["h", "q"]).apply(summ)
    sp = {}
    for col in ["p20", "p5", "pos", "vr"]:
        for h in [5, 10, 20]:
            dd = df[df.h == h].dropna(subset=[col, "unus"])
            r, p = stats.spearmanr(dd[col], dd["unus"])
            sp[f"{col}_h{h}"] = (round(r, 3), round(p, 3), len(dd))
    out["spearman_vs_unusual"] = pd.Series({k: str(v) for k, v in sp.items()})
    d2 = df.dropna(subset=["pos"]).copy()
    d2["posq"] = pd.cut(d2["pos"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["by_h_rangepos"] = d2.groupby(["h", "posq"]).apply(summ)
    d3 = df.dropna(subset=["vr"]).copy()
    d3["vrq"] = d3.groupby("h")["vr"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["by_h_volratio_terc"] = d3.groupby(["h", "vrq"]).apply(summ)
    out["h10_by_coin"] = df[df.h == 10].groupby("coin").apply(summ)
    out["h10_by_year"] = df[df.h == 10].groupby("yr").apply(summ)
    return out
