def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, h_, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = (h_ - l)
            ar = rng.rolling(20, min_periods=20).mean()
            sh = (np.minimum(o, c) - l) / ar
            ush = (h_ - np.maximum(o, c)) / ar
            body = (c - o) / ar
            clv = (c - l) / rng.replace(0, np.nan)
            r1 = c / c.shift(1) - 1
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            n = len(b)
            for hh in H:
                fwd = c.shift(-hh) / c - 1
                grid = np.arange(0, n, hh)
                for i in grid:
                    if i + hh >= n:
                        continue
                    rows.append(dict(coin=coin, win=w, h=hh, i=i, ret=fwd.iloc[i], sh=sh.iloc[i], ush=ush.iloc[i],
                                     body=body.iloc[i], clv=clv.iloc[i], r1=r1.iloc[i], cc=bool(cc.iloc[i]),
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year, day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["sh", "ex"])

    def summ(g):
        d = g.groupby("day")["ex"].sum()
        n = len(g); D = len(d)
        t = g["ex"].mean() / (np.sqrt((d - 0).pow(2).sum() * D / (D - 1)) / n) if D > 1 else np.nan
        return pd.Series(dict(n=n, days=D, mean_ex=g["ex"].mean(), mean_ret=g["ret"].mean(), t=t))

    out = {}
    cc = df[df.cc]
    out["cc_long_shadow_by_h"] = cc[cc.sh >= 0.5].groupby("h").apply(summ)
    out["cc_all_by_h"] = cc.groupby("h").apply(summ)
    out["all_regimes_long_shadow_by_h"] = df[df.sh >= 0.5].groupby("h").apply(summ)
    c3 = cc[cc.h == 3].copy()
    c3["shbin"] = pd.cut(c3.sh, [-0.01, 0.1, 0.25, 0.5, 0.75, 1.0, 10])
    out["cc_h3_by_shadow_bin"] = c3.groupby("shbin").apply(summ)
    c3["clvbin"] = pd.cut(c3.clv, [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
    out["cc_h3_by_close_location"] = c3.groupby("clvbin").apply(summ)
    c3["r1bin"] = pd.qcut(c3.r1, 5)
    out["cc_h3_by_day_return_q"] = c3.groupby("r1bin").apply(summ)
    c3["ushbin"] = pd.cut(c3.ush, [-0.01, 0.1, 0.25, 0.5, 1.0, 10])
    out["cc_h3_by_upper_shadow_bin"] = c3.groupby("ushbin").apply(summ)
    ls = cc[(cc.sh >= 0.5)]
    out["cc_ls_h3_by_coin"] = ls[ls.h == 3].groupby("coin").apply(summ)
    out["cc_ls_h3_by_year"] = ls[ls.h == 3].groupby("year").apply(summ)
    ls3 = ls[ls.h == 3].copy()
    ls3["bull"] = ls3.body > 0
    out["cc_ls_h3_by_green_body"] = ls3.groupby("bull").apply(summ)
    out["cc_ls_h3_by_close_loc"] = ls3.groupby(pd.cut(ls3.clv, [-0.01, 0.5, 0.7, 0.85, 1.01])).apply(summ)
    # graded corr in cc all bars
    for hh in H:
        g = cc[cc.h == hh]
        r = stats.spearmanr(g.sh, g.ex)
        out[f"cc_spearman_sh_ex_h{hh}"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(g)}"
        r2 = stats.spearmanr(g.clv, g.ex, nan_policy="omit")
        out[f"cc_spearman_clv_ex_h{hh}"] = f"rho {r2.correlation:.3f} p {r2.pvalue:.3f}"
        r3 = stats.spearmanr(g.r1, g.ex, nan_policy="omit")
        out[f"cc_spearman_r1_ex_h{hh}"] = f"rho {r3.correlation:.3f} p {r3.pvalue:.3f}"
    return out
