def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        # coin drift per horizon on non-overlapping grid of all windows
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs, ddof=1) if len(rs) > 1 else np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            dn = (c.diff() < 0).astype(float)
            dvol = (v * dn).rolling(10).sum()
            tvol = v.rolling(10).sum()
            share = dvol / tvol
            share_prev = share.shift(10)
            ret10 = c / c.shift(10) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fc = b["forecast"].astype(float)
            n = len(b)
            for h in H:
                for i in range(0, n - h, h):
                    if not rc.iloc[i] or np.isnan(share.iloc[i]):
                        continue
                    r = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     share=share.iloc[i], dshare=share.iloc[i] - share_prev.iloc[i],
                                     ret10=ret10.iloc[i], fc=fc.iloc[i],
                                     exfall=-(r - drift[(coin, h)][0]),
                                     year=str(b["timestamp"].iloc[i])[:4]))
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        return pd.Series(dict(n=len(g), mean_exfall=g.exfall.mean(),
                              t=(g.exfall.mean() / (g.exfall.std(ddof=1) / np.sqrt(len(g)))) if len(g) > 2 else np.nan,
                              corr_share=g[["share", "exfall"]].corr().iloc[0, 1] if len(g) > 2 else np.nan))
    up = df[df.ret10 > 0]
    out["rc_ret10up_by_h"] = up.groupby("h").apply(summ)
    out["rc_all_by_h"] = df.groupby("h").apply(summ)
    up5 = up[up.h == 5].copy()
    up5["q"] = pd.qcut(up5.share, 5, labels=False, duplicates="drop")
    out["h5_ret10up_by_share_quintile"] = up5.groupby("q").apply(lambda g: pd.Series(dict(n=len(g), share=g.share.mean(), exfall=g.exfall.mean(), t=g.exfall.mean()/(g.exfall.std()/np.sqrt(len(g))))))
    all5 = df[df.h == 5].copy()
    all5["q"] = pd.qcut(all5.share, 5, labels=False, duplicates="drop")
    out["h5_allrc_by_share_quintile"] = all5.groupby("q").apply(lambda g: pd.Series(dict(n=len(g), share=g.share.mean(), exfall=g.exfall.mean(), t=g.exfall.mean()/(g.exfall.std()/np.sqrt(len(g))))))
    all5["dq"] = pd.qcut(all5.dshare, 5, labels=False, duplicates="drop")
    out["h5_allrc_by_dshare_quintile"] = all5.groupby("dq").apply(lambda g: pd.Series(dict(n=len(g), dshare=g.dshare.mean(), exfall=g.exfall.mean(), t=g.exfall.mean()/(g.exfall.std()/np.sqrt(len(g))))))
    sh = up5[up5.share > 0.5]
    out["h5_up_share>half_by_coin"] = sh.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), exfall=g.exfall.mean())))
    out["h5_up_share>half_by_year"] = sh.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), exfall=g.exfall.mean())))
    out["h5_up_share>half_fc<0_vs_fc0"] = sh.groupby(sh.fc < 0).apply(lambda g: pd.Series(dict(n=len(g), exfall=g.exfall.mean())))
    for h in H:
        g = up[up.h == h]
        out[f"h{h}_up_share>half_vs_not"] = g.groupby(g.share > 0.5).apply(lambda x: pd.Series(dict(n=len(x), exfall=x.exfall.mean(), t=x.exfall.mean()/(x.exfall.std()/np.sqrt(len(x))))))
    return out
