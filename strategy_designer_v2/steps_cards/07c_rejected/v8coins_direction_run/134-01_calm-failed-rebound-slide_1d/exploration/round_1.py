def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            g = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                g += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(g) if g else np.nan, np.std(g, ddof=1) if len(g) > 1 else np.nan)
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r = c.pct_change()
            sd = r.rolling(20).std()
            z1 = r / sd
            n = len(df)
            for t in range(3, n):
                f = t - 2
                if not (z1.iloc[f] <= -2):
                    continue
                rec = dict(coin=coin, w=w, t=t,
                           ag=df["regime_agitation"].iloc[t], ag_f=df["regime_agitation"].iloc[f],
                           tr=df["regime_trend"].iloc[t],
                           fallz=z1.iloc[f], slide=(c.iloc[t] / c.iloc[f] - 1) / sd.iloc[f],
                           day=df["timestamp"].iloc[t])
                for h in H:
                    if t + h < n:
                        rec[f"ex{h}"] = c.iloc[t + h] / c.iloc[t] - 1 - drift[(coin, h)][0]
                    if f + h + 2 < n:
                        rec[f"exf{h}"] = c.iloc[f + h] / c.iloc[f] - 1 - drift[(coin, h)][0] if f + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    # greedy non-overlap per coin/window at 10
    keep = []
    for (coin, w), g in d.groupby(["coin", "w"]):
        last = -999
        for i, r in g.sort_values("t").iterrows():
            if r.t - last >= 10:
                keep.append(i); last = r.t
    d = d.loc[keep]
    d["day"] = pd.to_datetime(d["day"]).dt.floor("D")

    def summ(g, col="ex10"):
        x = g[col].dropna()
        if len(x) < 3: return pd.Series(dict(n=len(x)))
        dd = g.dropna(subset=[col]).groupby("day")[col].sum()
        nd = g.dropna(subset=[col]).groupby("day")[col].count()
        m = x.mean()
        dev = g.dropna(subset=[col]).assign(dv=lambda q: q[col] - m).groupby("day")["dv"].sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return pd.Series(dict(n=len(x), days=len(dd), mean=m, t_day=m / se if se > 0 else np.nan,
                              share_neg=(x < 0).mean()))
    out = {}
    d["slidebin"] = np.where(d.slide < 0, "slide", "rebound")
    for h in H:
        out[f"by ag x slide, ex{h} from t"] = d.groupby(["ag", "slidebin"]).apply(lambda g: summ(g, f"ex{h}"))
    out["by ag, ex10 from fall day"] = d.groupby("ag").apply(lambda g: summ(g, "exf10"))
    cal = d[d.ag == "calm"].copy()
    cal["slideq"] = pd.qcut(cal.slide, 4, labels=False, duplicates="drop")
    out["calm by slide quartile"] = cal.groupby("slideq").apply(lambda g: pd.concat([summ(g), pd.Series(dict(slide=g.slide.mean()))]))
    cal["fallq"] = pd.qcut(cal.fallz, 3, labels=False, duplicates="drop")
    out["calm by fall size tercile"] = cal.groupby("fallq").apply(lambda g: pd.concat([summ(g), pd.Series(dict(fallz=g.fallz.mean()))]))
    out["calm by coin"] = cal.groupby("coin").apply(summ)
    out["calm by window"] = cal.groupby("w").apply(summ)
    out["calm by trend"] = cal.groupby("tr").apply(summ)
    out["calm corr slide-ex10"] = float(cal[["slide", "ex10"]].dropna().corr().iloc[0, 1])
    out["calm corr fallz-ex10"] = float(cal[["fallz", "ex10"]].dropna().corr().iloc[0, 1])
    return out
