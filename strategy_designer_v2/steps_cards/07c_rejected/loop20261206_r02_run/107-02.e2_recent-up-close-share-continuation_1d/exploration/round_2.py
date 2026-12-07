def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    hs = [5, 10, 20]
    coin_mean = {}
    for c in bars:
        for h in hs:
            r = []
            for w, df in bars[c].items():
                cl = df["close"].values
                idx = np.arange(0, len(cl) - h, h)
                r.extend(cl[idx + h] / cl[idx] - 1)
            coin_mean[(c, h)] = np.mean(r) if r else np.nan
    out = {}
    allres = []
    byh = {}
    for h in hs:
        rows = []
        for c in bars:
            for w, df in bars[c].items():
                df = df.reset_index(drop=True)
                cl = df["close"]
                ret = cl.pct_change()
                up = (ret > 0).astype(float); up[ret.isna()] = np.nan
                feats = dict(
                    s10=up.rolling(10).mean(), s20=up.rolling(20).mean(), s30=up.rolling(30).mean(),
                    p10=cl / cl.shift(10) - 1, p20=cl / cl.shift(20) - 1, p30=cl / cl.shift(30) - 1,
                    er20=(np.log(cl / cl.shift(20))) / np.log1p(ret).abs().rolling(20).sum(),
                    conc10=ret.clip(lower=0).rolling(10).max() / ret.clip(lower=0).rolling(10).sum(),
                    vol20=ret.rolling(20).std(),
                )
                rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
                n = len(df)
                for i in range(0, n - h, h):
                    if not rc.iloc[i]:
                        continue
                    rec = dict(coin=c, win=w, day=pd.Timestamp(df["timestamp"].iloc[i]).floor("D"),
                               year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                               f=cl.iloc[i + h] / cl.iloc[i] - 1 - coin_mean[(c, h)])
                    for k, v in feats.items():
                        rec[k] = v.iloc[i]
                    rows.append(rec)
        d = pd.DataFrame(rows)
        d["p20z"] = d["p20"] / (d["vol20"] * np.sqrt(20))
        byh[h] = d
        for feat in ["s10", "s20", "s30", "p10", "p20", "p30", "p20z", "er20", "conc10"]:
            x = d[[feat, "f"]].dropna()
            sl = stats.linregress(x[feat], x["f"])
            allres.append(dict(h=h, feat=feat, n=len(x), corr=sl.rvalue, t=sl.slope / sl.stderr))
        # multi: each steadiness measure with p20 control
        for feat in ["s10", "s20", "s30", "er20", "conc10"]:
            x = d[[feat, "p20", "f"]].dropna()
            X = np.column_stack([np.ones(len(x)), x[feat], x["p20"]])
            b, *_ = np.linalg.lstsq(X, x["f"].values, rcond=None)
            e = x["f"].values - X @ b
            cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(x) - 3)
            allres.append(dict(h=h, feat=f"{feat}|p20", n=len(x), corr=np.nan, t=b[1] / np.sqrt(cov[1, 1])))
            allres.append(dict(h=h, feat=f"p20|{feat}", n=len(x), corr=np.nan, t=b[2] / np.sqrt(cov[2, 2])))
    out["corr_t"] = pd.DataFrame(allres)
    d = byh[10]
    x = d.dropna(subset=["p20"])
    x["q"] = pd.qcut(x["p20"], 4, labels=False)
    out["p20_quartile_f10"] = x.groupby("q")["f"].agg(["mean", "count"])
    # day-clustered t for p20 slope at 10 and 20
    cl_t = {}
    for h in [10, 20]:
        dd = byh[h].dropna(subset=["p20"])
        sl = stats.linregress(dd["p20"], dd["f"])
        e = dd["f"] - (sl.intercept + sl.slope * dd["p20"])
        xc = dd["p20"] - dd["p20"].mean()
        s = (xc * e).groupby(dd["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (xc ** 2).sum()
        cl_t[h] = dict(slope=sl.slope, t_cluster=sl.slope / se, ndays=dd["day"].nunique(), n=len(dd))
    out["p20_cluster"] = pd.DataFrame(cl_t)
    out["p20_by_coin_f10"] = x.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), corr=g[["p20", "f"]].corr().iloc[0, 1])))
    out["p20_by_year_f10"] = x.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), corr=g[["p20", "f"]].corr().iloc[0, 1])))
    return out
