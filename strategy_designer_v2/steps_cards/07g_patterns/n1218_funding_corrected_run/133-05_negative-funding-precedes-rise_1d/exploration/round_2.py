def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - 5, 5):
                allr.append(c[i+5]/c[i]-1)
        drift = np.mean(allr); sd = np.std(allr, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; f = b["funding_rate"].astype(float)
            m = f.rolling(60, min_periods=20).mean(); s = f.rolling(60, min_periods=20).std()
            fz = (f - m) / s
            f3 = f.rolling(3, min_periods=2).mean()
            fz3 = (f3 - m) / s
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=10).std()
            z1 = r1 / vol20.shift(1)
            r5p = c / c.shift(5) - 1
            r20p = c / c.shift(20) - 1
            dfz = fz - fz.shift(5)
            for i in range(0, len(b) - 5, 5):
                fwd = c.iloc[i+5]/c.iloc[i]-1
                rows.append(dict(coin=coin, w=w, day=str(b["timestamp"].iloc[i])[:10],
                                 fz=fz.iloc[i], fz3=fz3.iloc[i], dfz=dfz.iloc[i], f=f.iloc[i],
                                 z1=z1.iloc[i], r5p=r5p.iloc[i], r20p=r20p.iloc[i],
                                 tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 ex=(fwd-drift)/sd, exr=fwd-drift))
    d = pd.DataFrame(rows)
    out = {}
    def ct(g, col="ex"):
        # day-clustered t of mean
        x = g[col]; mu = x.mean()
        ds = (x - mu).groupby(g["day"]).sum()
        K = len(ds)
        se = np.sqrt((ds**2).sum() * K/(K-1)) / len(x) if K > 1 else np.nan
        return pd.Series({"n": len(x), "days": K, "mean_ex_sd": mu, "mean_exr_pct": g["exr"].mean()*100, "t_day": mu/se})
    d1 = d.dropna(subset=["fz"]).copy()
    d1["fzd"] = pd.qcut(d1["fz"], 10, labels=False)
    out["fz decile clustered"] = d1.groupby("fzd").apply(ct).round(3)
    d1["top"] = (d1["fzd"] >= 8).astype(int); d1["bot"] = (d1["fzd"] <= 1).astype(int)
    out["top20% fz by window"] = d1[d1.top == 1].groupby("w").apply(ct).round(3)
    out["bot20% fz by window"] = d1[d1.bot == 1].groupby("w").apply(ct).round(3)
    out["top20% fz by coin"] = d1[d1.top == 1].groupby("coin").apply(ct).round(3)
    # |fz| graded: correlation of |fz| with ex
    a = d1.dropna(subset=["fz"])
    out["corr |fz| vs ex"] = pd.Series({"r": stats.pearsonr(a["fz"].abs(), a["ex"])[0], "p": stats.pearsonr(a["fz"].abs(), a["ex"])[1], "n": len(a)}).round(4)
    out["corr fz vs ex (linear)"] = pd.Series({"r": stats.pearsonr(a["fz"], a["ex"])[0], "p": stats.pearsonr(a["fz"], a["ex"])[1]}).round(4)
    # overlap top fz with big up days / past returns
    out["mean of z1, r5p, r20p by fz decile"] = d1.groupby("fzd")[["z1", "r5p", "r20p"]].mean().round(3)
    # regression ex ~ fz + |z1| + z1 + r5p
    e = d1.dropna(subset=["z1", "r5p"]).copy()
    X = np.column_stack([np.ones(len(e)), e["fz"], e["fz"].abs(), e["z1"], e["z1"].abs(), e["r5p"]])
    beta, *_ = np.linalg.lstsq(X, e["ex"].values, rcond=None)
    res = e["ex"].values - X @ beta
    s2 = res.var(ddof=X.shape[1]); cov = s2 * np.linalg.inv(X.T @ X)
    out["OLS ex on fz,|fz|,z1,|z1|,r5p"] = pd.DataFrame({"beta": beta, "t": beta/np.sqrt(np.diag(cov))}, index=["c","fz","|fz|","z1","|z1|","r5p"]).round(3)
    # |z1| (big day either way) clustered by quintile
    e["az1q"] = pd.qcut(e["z1"].abs(), 5, labels=False)
    out["|last day z| quintile clustered"] = e.groupby("az1q").apply(ct).round(3)
    e["big"] = (e["az1q"] == 4)
    out["big |z1| by window"] = e[e.big].groupby("w").apply(ct).round(3)
    out["big |z1| by trend"] = e[e.big].groupby("tr").apply(ct).round(3)
    out["top20% fz by trend"] = d1[d1.top == 1].groupby("tr").apply(ct).round(3)
    return out
