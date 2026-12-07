def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    # coin mean returns per horizon over all windows (non-overlapping grid)
    hs = [3, 5, 10, 20]
    coin_mean = {}
    for c in bars:
        for h in hs:
            r = []
            for w, df in bars[c].items():
                cl = df["close"].values
                idx = np.arange(0, len(cl) - h, h)
                r.extend(cl[idx + h] / cl[idx] - 1)
            coin_mean[(c, h)] = np.mean(r) if r else np.nan
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            cl = df["close"]
            up = (cl.diff() > 0).astype(float)
            up[cl.diff().isna()] = np.nan
            share10 = up.rolling(10).mean()
            share20 = up.rolling(20).mean()
            past10 = cl / cl.shift(10) - 1
            past20 = cl / cl.shift(20) - 1
            ret = cl.pct_change()
            vol20 = ret.rolling(20).std()
            # concentration: share of 10d gain from largest up day
            maxup = ret.rolling(10).max()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            n = len(df)
            for i in range(0, n, 10):
                rec = dict(coin=c, win=w, i=i, day=df["timestamp"].iloc[i], rc=bool(rc.iloc[i]),
                           s10=share10.iloc[i], s20=share20.iloc[i], p10=past10.iloc[i], p20=past20.iloc[i],
                           vol=vol20.iloc[i], maxup=maxup.iloc[i], fc=df["forecast"].iloc[i])
                for h in hs:
                    rec[f"f{h}"] = cl.iloc[i + h] / cl.iloc[i] - 1 - coin_mean[(c, h)] if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    d["dayk"] = pd.to_datetime(d["day"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["day"]).dt.year
    rcd = d[d.rc].dropna(subset=["s10"])
    out = {}
    out["n_rc_grid"] = len(rcd)
    # buckets of share
    rcd["sb"] = pd.cut(rcd["s10"], [-0.01, 0.35, 0.45, 0.55, 0.65, 1.0])
    g = rcd.groupby("sb", observed=True)
    out["by_share10"] = pd.DataFrame({h: g[f"f{h}"].mean() for h in hs}).assign(n=g.size())
    # correlation/t by horizon, share10 and share20, and partial on past
    res = []
    for feat in ["s10", "s20", "p10", "p20", "maxup"]:
        for h in hs:
            x = rcd[[feat, f"f{h}"]].dropna()
            if len(x) > 10:
                r, p = stats.pearsonr(x[feat], x[f"f{h}"])
                sl = stats.linregress(x[feat], x[f"f{h}"])
                res.append(dict(feat=feat, h=h, n=len(x), corr=r, t=sl.slope / sl.stderr))
    out["corr"] = pd.DataFrame(res)
    # residual share after past10
    res2 = []
    for h in hs:
        x = rcd[["s10", "p10", "vol", f"f{h}"]].dropna()
        X = np.column_stack([np.ones(len(x)), x["s10"], x["p10"] / x["vol"]])
        b, *_ = np.linalg.lstsq(X, x[f"f{h}"].values, rcond=None)
        e = x[f"f{h}"].values - X @ b
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(x) - 3)
        res2.append(dict(h=h, n=len(x), b_s10=b[1], t_s10=b[1] / np.sqrt(cov[1, 1]), b_pz=b[2], t_pz=b[2] / np.sqrt(cov[2, 2])))
    out["multi"] = pd.DataFrame(res2)
    # by coin, year
    out["by_coin"] = rcd.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), corr10=x[["s10", "f10"]].corr().iloc[0, 1], mean_f10=x["f10"].mean())))
    out["by_year"] = rcd.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), corr10=x[["s10", "f10"]].corr().iloc[0, 1], mean_f10=x["f10"].mean())))
    # past10 rise buckets x high/low share
    rcd["pb"] = pd.qcut(rcd["p10"], 3, labels=["lowrise", "mid", "highrise"])
    rcd["hs"] = rcd["s10"] >= rcd["s10"].median()
    out["rise_x_share_f10"] = rcd.groupby(["pb", "hs"], observed=True)["f10"].agg(["mean", "count"])
    out["rise_x_share_f20"] = rcd.groupby(["pb", "hs"], observed=True)["f20"].agg(["mean", "count"])
    # all regimes comparison
    od = d.dropna(subset=["s10"])
    out["all_regimes_corr10"] = od[["s10", "f10"]].corr().iloc[0, 1]
    out["all_n"] = len(od)
    return out
