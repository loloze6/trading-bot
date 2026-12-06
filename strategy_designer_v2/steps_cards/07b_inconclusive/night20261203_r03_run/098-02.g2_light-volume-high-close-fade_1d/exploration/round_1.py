def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for H in [1, 2, 3, 5]:
            rr = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    rr.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rr) if rr else np.nan
            usual[(coin, H)] = np.std(rr, ddof=1) if len(rr) > 1 else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            fc = df["forecast"].values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            loc = (df["close"] - df["low"]) / (df["high"] - df["low"])
            nh = df.get("debug_info.components.near_high.post_pipeline_value")
            lv = df.get("debug_info.components.light_volume.post_pipeline_value")
            prevret = df["close"].pct_change().values
            for H in [1, 2, 3, 5]:
                for i in range(0, len(c) - H, 2 if H == 2 else H):
                    if fc[i] < 0:
                        ex = -((c[i + H] / c[i] - 1) - drift[(coin, H)])
                        tot = -(c[i + H] / c[i] - 1)
                        rows.append(dict(coin=coin, w=w, year=yr[i], H=H, day=day[i], f=fc[i],
                                         ex=ex, tot=tot, loc=loc.iloc[i],
                                         nh=nh.iloc[i] if nh is not None else np.nan,
                                         lv=lv.iloc[i] if lv is not None else np.nan,
                                         r1=prevret[i] / usual[(coin, 1)] if usual[(coin, 1)] else np.nan))
    d = pd.DataFrame(rows)
    def summ(g):
        s = g.groupby("day")["ex"].sum()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) * (s.sum() / g["ex"].sum() if False else 1) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean_ex=g["ex"].mean(), mean_tot=g["tot"].mean(),
                              t_ex=g["ex"].mean()/(g["ex"].std(ddof=1)/np.sqrt(len(g))) if len(g)>1 else np.nan,
                              hit=(g["ex"] > 0).mean()))
    out = {}
    out["by_H"] = d.groupby("H").apply(summ)
    d2 = d[d.H == 2].copy()
    out["H2_by_coin"] = d2.groupby("coin").apply(summ)
    out["H2_by_year"] = d2.groupby("year").apply(summ)
    out["H2_by_window"] = d2.groupby("w").apply(summ)
    d2["fq"] = pd.qcut(d2["f"].abs(), 3, labels=["weak", "mid", "strong"])
    out["H2_by_f_tercile"] = d2.groupby("fq").apply(summ)
    d2["nhq"] = pd.qcut(d2["nh"].abs().rank(method="first"), 3, labels=["lo", "mid", "hi"])
    d2["lvq"] = pd.qcut(d2["lv"].abs().rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["H2_by_nearhigh_part"] = d2.groupby("nhq").apply(summ)
    out["H2_by_lightvol_part"] = d2.groupby("lvq").apply(summ)
    d2["r1q"] = pd.qcut(d2["r1"].rank(method="first"), 3, labels=["small/neg rise", "mid", "big rise"])
    out["H2_by_dayrise_scaled"] = d2.groupby("r1q").apply(summ)
    out["H2_corr"] = pd.Series(dict(ex_vs_absf=stats.spearmanr(d2["ex"], d2["f"].abs())[0],
                                    ex_vs_nh=stats.spearmanr(d2["ex"], d2["nh"].abs(), nan_policy="omit")[0],
                                    ex_vs_lv=stats.spearmanr(d2["ex"], d2["lv"].abs(), nan_policy="omit")[0],
                                    ex_vs_r1=stats.spearmanr(d2["ex"], d2["r1"], nan_policy="omit")[0]))
    return out
