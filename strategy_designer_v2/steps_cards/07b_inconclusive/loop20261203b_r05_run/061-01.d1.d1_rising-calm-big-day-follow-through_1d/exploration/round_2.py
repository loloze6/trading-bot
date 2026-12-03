def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            r1 = pd.Series(c).pct_change()
            sd30 = r1.rolling(30, min_periods=30).std(ddof=1)
            z = (r1 / sd30).values
            n = len(df)
            for h in (5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                                     ret=c[i + h] / c[i] - 1,
                                     fc=df["forecast"].iloc[i], z=z[i], r1=r1.iloc[i],
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    a = pd.DataFrame(rows)
    a["mean_h"] = a.groupby(["coin", "h"])["ret"].transform("mean")
    a["ex"] = a["ret"] - a["mean_h"]
    ir = a[(a.tr == "rising") & (a.ag == "calm")].dropna(subset=["z", "ex"])
    out = {}

    def summ(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 8 or d[x].std() == 0:
            return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan, spearman=np.nan, sp_p=np.nan))
        res = stats.linregress(d[x], d["ex"])
        rho, p = stats.spearmanr(d[x], d["ex"])
        return pd.Series(dict(n=len(d), slope=res.slope, t=res.slope / res.stderr, spearman=rho, sp_p=p))

    tab = {}
    for h in (5, 10):
        d = ir[ir.h == h]
        tab[f"h{h}_z_all"] = summ(d, "z")
        tab[f"h{h}_z_pos"] = summ(d[d.z > 0], "z")
        tab[f"h{h}_fc_all"] = summ(d, "fc")
        tab[f"h{h}_r1_all"] = summ(d, "r1")
        zc = d.copy(); zc["zc"] = zc.z.clip(-2, 2)
        tab[f"h{h}_zclip2_all"] = summ(zc, "zc")
        tab[f"h{h}_z_all_drop_top3"] = summ(d.drop(d.ex.abs().nlargest(3).index), "z")
        tab[f"h{h}_z_pos_drop_top3"] = summ(d[d.z > 0].drop(d[d.z > 0].ex.abs().nlargest(3).index), "z")
    out["robustness"] = pd.DataFrame(tab).T
    d5 = ir[ir.h == 5]
    out["corr_fc_z_h5_pos"] = float(d5[d5.z > 0][["fc", "z"]].corr().iloc[0, 1])
    out["h5_zpos_by_coin"] = d5[d5.z > 0].groupby("coin").apply(lambda d: summ(d, "z"))
    out["h5_zpos_by_year"] = d5[d5.z > 0].groupby("year").apply(lambda d: summ(d, "z"))
    d5p = d5[d5.z > 0].copy()
    d5p["zq"] = pd.qcut(d5p.z, 3, labels=["low", "mid", "high"])
    out["h5_zpos_terciles"] = d5p.groupby("zq").agg(n=("ex", "size"), z_mean=("z", "mean"), ex_mean=("ex", "mean"), ret_mean=("ret", "mean"))
    return out
