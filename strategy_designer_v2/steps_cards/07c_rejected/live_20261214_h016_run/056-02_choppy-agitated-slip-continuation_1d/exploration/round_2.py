def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin in bars:
        for h in [3, 5, 10]:
            rs = []
            for w, b in bars[coin].items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs, ddof=1) if len(rs) > 1 else np.nan)
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            p20 = c / c.shift(20) - 1
            vr10 = r1.rolling(10).std() / r1.rolling(60, min_periods=30).std()
            vr5 = r1.rolling(5).std() / r1.rolling(60, min_periods=30).std()
            vr20 = r1.rolling(20).std() / r1.rolling(90, min_periods=45).std()
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in [3, 5, 10]:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not reg.iloc[i]:
                        continue
                    f = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, yr=yr.iloc[i], day=str(b["timestamp"].iloc[i])[:10],
                                     p20=p20.iloc[i], vr10=vr10.iloc[i], vr5=vr5.iloc[i], vr20=vr20.iloc[i],
                                     fwd=f, unus=f - drift[(coin, h)][0], usual=drift[(coin, h)][1]))
    df = pd.DataFrame(rows)
    df["str"] = df["unus"] / df["usual"]
    out = {}
    def summ(g):
        x = g["unus"].dropna()
        dd = g.dropna(subset=["unus"]).groupby("day")["unus"].sum()
        tday = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) * len(dd) / len(x) * len(x) / len(dd) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(x), days=g["day"].nunique(), mean_unus=x.mean(), mean_tot=g["fwd"].mean(),
                              strength=g["str"].mean(),
                              t=x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                              t_day=tday, share_up=(g["fwd"] > 0).mean()))
    for col in ["vr5", "vr10", "vr20"]:
        d = df.dropna(subset=[col]).copy()
        d["q"] = d.groupby("h")[col].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
        out[f"{col}_terc"] = d.groupby(["h", "q"]).apply(summ)
    sp = {}
    for col in ["vr5", "vr10", "vr20"]:
        for h in [3, 5, 10]:
            dd = df[df.h == h].dropna(subset=[col, "unus"])
            r, p = stats.spearmanr(dd[col], dd["unus"])
            sp[f"{col}_h{h}"] = f"{r:.3f} p{p:.3f} n{len(dd)}"
    out["spearman"] = pd.Series(sp)
    d = df[(df.h == 5)].dropna(subset=["vr10"]).copy()
    d["low"] = d["vr10"] <= d["vr10"].quantile(1/3)
    lo = d[d["low"]]
    out["h5_lowvr_by_coin"] = lo.groupby("coin").apply(summ)
    out["h5_lowvr_by_year"] = lo.groupby("yr").apply(summ)
    d["p20s"] = np.where(d["p20"] < 0, "down", "up")
    out["h5_vr_x_p20"] = d.dropna(subset=["p20"]).groupby(["low", "p20s"]).apply(summ)
    d["vr_below1"] = d["vr10"] < 1
    out["h5_vr_below1"] = d.groupby("vr_below1").apply(summ)
    return out
