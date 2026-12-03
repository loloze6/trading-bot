def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H_list = [3, 5, 10, 20]
    # coin mean h-return over all windows (non-overlapping grid)
    drift = {}
    for c in bars:
        for h in H_list:
            rs = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            cl = df["close"].values
            fc = df["forecast"].values
            inreg = ((df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")).values
            r = pd.Series(cl).pct_change()
            sd30 = r.rolling(30).std().values
            r5 = pd.Series(cl).pct_change(5).values
            r20 = pd.Series(cl).pct_change(20).values
            ts = pd.to_datetime(df["timestamp"])
            for h in H_list:
                for i in range(0, len(cl) - h, 10 if h <= 10 else h):
                    if fc[i] < 0:
                        ret = cl[i + h] / cl[i] - 1
                        rows.append(dict(coin=c, win=w, h=h, f=fc[i], inreg=inreg[i],
                                         tot=-ret, exc=-(ret - drift[(c, h)]),
                                         z5=r5[i] / (sd30[i] * np.sqrt(5)) if sd30[i] > 0 else np.nan,
                                         r20=r20[i], year=ts.iloc[i].year, day=ts.iloc[i].normalize()))
    d = pd.DataFrame(rows)

    def tclust(g):
        dev = g["exc"] - g["exc"].mean()
        s = dev.groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean=g["exc"].mean(),
                              tot=g["tot"].mean(), t=g["exc"].mean() / se if se > 0 else np.nan))
    out["by_h"] = d.groupby("h").apply(tclust)
    d10 = d[d.h == 10]
    out["h10_by_coin"] = d10.groupby("coin").apply(tclust)
    out["h10_by_win"] = d10.groupby("win").apply(tclust)
    out["h10_by_year"] = d10.groupby("year").apply(tclust)
    d10 = d10.copy()
    d10["fq"] = pd.qcut(d10["f"].rank(method="first"), 4, labels=["strongest", "q2", "q3", "weakest"])
    out["h10_by_forecast_quartile"] = d10.groupby("fq").apply(tclust)
    d10["r20s"] = np.where(d10["r20"] < 0, "20d_down", "20d_up")
    out["h10_by_prior20d"] = d10.groupby("r20s").apply(tclust)
    for h in [5, 20]:
        dh = d[d.h == h].copy()
        dh["fq"] = pd.qcut(dh["f"].rank(method="first"), 2, labels=["strong", "weak"])
        out[f"h{h}_by_forecast_half"] = dh.groupby("fq").apply(tclust)
    out["inreg_share"] = d10["inreg"].mean()
    return out
