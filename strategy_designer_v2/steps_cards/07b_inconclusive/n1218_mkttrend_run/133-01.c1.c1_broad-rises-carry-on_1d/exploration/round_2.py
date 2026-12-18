def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [3, 5]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values.astype(float)
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.nanmean(rs) if rs else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            closes = [b["close"]] + [b[f"other_close_{k}"] for k in range(1, 12) if f"other_close_{k}" in b]
            C = pd.concat(closes, axis=1).astype(float)
            C.columns = range(C.shape[1])
            lr3 = np.log(C / C.shift(3))
            mkt = lr3.mean(axis=1)
            n = lr3.notna().sum(axis=1)
            br = ((lr3 > 0).sum(axis=1) - (lr3 < 0).sum(axis=1)) / n.replace(0, np.nan)
            share_up = (lr3 > 0).sum(axis=1) / n.replace(0, np.nan)
            c = b["close"].values.astype(float)
            f = b["forecast"].values.astype(float)
            L = len(c)
            for h in H:
                for i in np.arange(0, L - h, h):
                    fm = np.log(C.iloc[i + h] / C.iloc[i]).mean()
                    rows.append(dict(coin=coin, win=w, h=h, day=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     f=f[i], mkt=mkt.iloc[i], br=br.iloc[i], su=share_up.iloc[i],
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     rel=np.log(c[i + h] / c[i]) - fm, fwdm=fm))
    df = pd.DataFrame(rows).dropna(subset=["ex"])
    def wsum(g, wcol=None):
        g = g.copy()
        wt = g[wcol] if wcol else pd.Series(1.0, index=g.index)
        m = (g["ex"] * wt).sum() / wt.sum()
        g["dev"] = wt * (g["ex"] - m)
        d = g.groupby("day")["dev"].sum()
        se = np.sqrt((d ** 2).sum()) / wt.sum()
        dr = g.groupby("day")["rel"].mean()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_ex_pct=100 * m, t_day=m / se,
                              rel_pct=100 * g["rel"].mean(),
                              t_rel=dr.mean() / (dr.std() / np.sqrt(len(dr))),
                              mkt_fwd_pct=100 * g["fwdm"].mean()))
    out = {}
    pos = df[df.f > 0]
    out["fcast_pos_weighted_by_h"] = pos.groupby("h").apply(lambda g: wsum(g, "f"))
    p3 = pos[pos.h == 3].copy()
    p3["fq"] = pd.qcut(p3.f, 4, labels=["q1", "q2", "q3", "q4"])
    out["fcast3_quartile"] = p3.groupby("fq").apply(wsum)
    out["fcast3_by_year"] = p3.groupby("year").apply(lambda g: wsum(g, "f"))
    out["fcast3_top_half_by_year"] = p3[p3.f > p3.f.median()].groupby("year").apply(wsum)
    out["fcast3_by_agitation"] = p3.groupby("ag").apply(lambda g: wsum(g, "f"))
    out["fcast3_by_trend"] = p3.groupby("trend").apply(lambda g: wsum(g, "f"))
    u3 = df[(df.h == 3) & (df.mkt > 0)].copy()
    u3["suq"] = pd.cut(u3.su, [0, 0.5, 0.67, 0.84, 1.01])
    out["up3_by_share_up"] = u3.groupby("suq").apply(wsum)
    u5 = pos[pos.h == 5].copy()
    u5["fq"] = pd.qcut(u5.f, 4, labels=["q1", "q2", "q3", "q4"])
    out["fcast5_quartile"] = u5.groupby("fq").apply(wsum)
    return out
