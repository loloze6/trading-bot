def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3, 5, 7, 10]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs))
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            o = df["open"].values
            rng = (df["high"] - df["low"]).values
            mr = pd.Series(rng).rolling(20).mean().values
            ratio = rng / mr - 1
            dayret = c / o - 1
            ret1 = pd.Series(c).pct_change(1).values
            reg = ((df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            for h in H:
                m, s = drift[(coin, h)]
                for i in range(0, len(c) - h, h):
                    if not reg[i] or np.isnan(ratio[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, year=yr[i], day=day[i], h=h, ratio=ratio[i],
                                     dayret=dayret[i], ret1=ret1[i], ex=r - m, z=(r - m) / s))
    d = pd.DataFrame(rows)
    def tday(g):
        dev = g.ex - g.ex.mean()
        sd = dev.groupby(g.day).sum()
        D = len(sd)
        se = np.sqrt((sd ** 2).sum() * D / max(D - 1, 1)) / len(g)
        return g.ex.mean() / se if se > 0 else np.nan
    def summ(g):
        return pd.Series({"n": len(g), "days": g.day.nunique(), "mean_ex%": 100 * g.ex.mean(),
                          "t_day": tday(g), "mean_z": g.z.mean()})
    d["down"] = d.dayret < 0
    d["wide"] = d.ratio > 0
    out = {}
    out["by_h_wide_down"] = d.groupby(["h", "wide", "down"]).apply(summ)
    dd = d[d.down]
    out["spearman_ratio_in_down_by_h"] = dd.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.ratio, g.ex), index=["rho", "p"]))
    du = d[~d.down]
    out["spearman_ratio_in_up_by_h"] = du.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.ratio, g.ex), index=["rho", "p"]))
    d5 = d[d.h == 5].copy()
    dn5 = d5[d5.down].copy()
    dn5["rt"] = pd.qcut(dn5.ratio, 3, labels=["narrow", "mid", "wide"])
    out["h5_down_by_ratio_tercile"] = dn5.groupby("rt").apply(summ)
    up5 = d5[~d5.down].copy()
    up5["rt"] = pd.qcut(up5.ratio, 3, labels=["narrow", "mid", "wide"])
    out["h5_up_by_ratio_tercile"] = up5.groupby("rt").apply(summ)
    wd = d5[d5.wide & d5.down]
    out["h5_widedown_by_coin"] = wd.groupby("coin").apply(summ)
    out["h5_widedown_by_year"] = wd.groupby("year").apply(summ)
    # graded signal: ratio clipped >=0 times down-day indicator, weighted mean over down days
    for h in H:
        g = d[(d.h == h) & d.down & (d.ratio > 0)]
        wgt = g.ratio
        out[f"h{h}_widedown_ratio_weighted_ex%"] = float(100 * (g.ex * wgt).sum() / wgt.sum())
    # all-days graded ratio, positive side, at h 7, 10
    out["by_h_wide_all"] = d.groupby(["h", "wide"]).apply(summ)
    return out
