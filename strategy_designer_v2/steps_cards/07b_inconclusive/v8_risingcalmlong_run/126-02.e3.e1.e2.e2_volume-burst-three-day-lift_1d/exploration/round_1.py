def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    VX = "debug_info.components.volume_excess.last_history_value"
    out = {}
    rows = []
    for coin, wins in bars.items():
        # drift per horizon over all windows
        for h in [1, 3, 5, 10]:
            allr = []
            per = []
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                n = len(df)
                idx = np.arange(0, n - h, h)
                r = c[idx + h] / c[idx] - 1
                allr.extend(r)
                v = df["volume"].values
                vm = pd.Series(v).shift(1).rolling(30, min_periods=20).mean().values
                vx = v / vm - 1
                dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
                for k, i in enumerate(idx):
                    per.append(dict(coin=coin, w=w, h=h, r=r[k], vx=vx[i], dr=dr[i],
                                    fc=df["forecast"].values[i],
                                    trend=df["regime_trend"].values[i], agit=df["regime_agitation"].values[i],
                                    year=pd.Timestamp(df["timestamp"].values[i]).year,
                                    day=pd.Timestamp(df["timestamp"].values[i]).normalize()))
            drift = np.nanmean(allr)
            for p in per:
                p["ex"] = p["r"] - drift
            rows.extend(per)
    D = pd.DataFrame(rows)
    rc = D[(D.trend == "rising") & (D.agit == "calm")].copy()
    rc["grp"] = np.where(rc.dr > 0, np.where(rc.fc > 0, "up_heavy(fc>0)", "up_light(fc=0)"), "down/flat")
    def summ(g):
        s = g.groupby("day")["ex"].sum()
        m = g["ex"].mean()
        se = np.sqrt(len(s)) * s.std() / len(g) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean_ex=m, t=m / se if se else np.nan,
                              mean_raw=g["r"].mean()))
    out["by_h_group"] = rc.groupby(["h", "grp"]).apply(summ)
    up = rc[(rc.dr > 0) & rc.vx.notna()].copy()
    up["vx_q"] = up.groupby("h")["vx"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["h3_up_by_vx_quintile"] = up[up.h == 3].groupby("vx_q").apply(lambda g: pd.Series(dict(n=len(g), vx=g.vx.median(), dr=g.dr.median(), mean_ex=g.ex.mean(), t=stats.ttest_1samp(g.ex, 0).statistic)))
    up["dr_q"] = up.groupby("h")["dr"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["h3_up_by_dayret_quartile"] = up[up.h == 3].groupby("dr_q").apply(lambda g: pd.Series(dict(n=len(g), dr=g.dr.median(), vx=g.vx.median(), mean_ex=g.ex.mean(), t=stats.ttest_1samp(g.ex, 0).statistic)))
    # regressions per h
    reg = {}
    for h in [1, 3, 5, 10]:
        g = up[up.h == h].dropna(subset=["vx", "dr", "ex"])
        X = np.column_stack([np.ones(len(g)), g.vx, g.dr])
        b, *_ = np.linalg.lstsq(X, g.ex.values, rcond=None)
        res = g.ex.values - X @ b
        s2 = res @ res / (len(g) - 3)
        cov = s2 * np.linalg.inv(X.T @ X)
        reg[h] = dict(n=len(g), b_vx=b[1], t_vx=b[1] / np.sqrt(cov[1, 1]), b_dr=b[2], t_dr=b[2] / np.sqrt(cov[2, 2]),
                      corr_vx_dr=np.corrcoef(g.vx, g.dr)[0, 1])
    out["regress_up_rc"] = pd.DataFrame(reg).T
    hv = rc[(rc.h == 3) & (rc.grp == "up_heavy(fc>0)")]
    out["h3_heavy_by_coin"] = hv.groupby("coin").apply(summ)
    out["h3_heavy_by_year"] = hv.groupby("year").apply(summ)
    lt = rc[(rc.h == 3) & (rc.grp == "up_light(fc=0)")]
    out["h3_light_by_year"] = lt.groupby("year").apply(summ)
    return out
