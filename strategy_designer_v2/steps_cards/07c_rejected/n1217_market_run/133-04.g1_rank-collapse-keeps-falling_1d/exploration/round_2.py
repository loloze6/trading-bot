def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10]
    drift, usual = {}, {}
    rows = []
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs)
            usual[(coin, h)] = np.std(rs, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = b["coin_rank"].values.astype(float)
            rp = np.r_[np.nan, r[:-1]]
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    f = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4], r=r[i], rp=rp[i], ret1=ret1[i],
                                     fwd=f, ex=f - drift[(coin, h)], z=(f - drift[(coin, h)]) / usual[(coin, h)],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["r", "rp"])

    def tc(s, day):
        n = len(s); m = s.mean()
        dev = (s - m).groupby(day).sum(); J = len(dev)
        se = np.sqrt((dev ** 2).sum() * J / (J - 1)) / n if J > 1 else np.nan
        return m, (m / se if se else np.nan), n, J

    out = {}
    d1 = df[df.h == 1]
    out["corr_rank_vs_day_return"] = float(d1[["r", "ret1"]].corr().iloc[0, 1])
    res = []
    for h in H:
        d = df[df.h == h]
        groups = {"collapse(top5->bot5)": (d.r <= 0.2) & (d.rp >= 0.8),
                  "jump(bot5->top5)": (d.r >= 0.8) & (d.rp <= 0.2),
                  "bottom5_today": d.r <= 0.2, "top5_today": d.r >= 0.8,
                  "mid_today": (d.r > 0.2) & (d.r < 0.8),
                  "drop>=0.5": (d.rp - d.r) >= 0.5, "rise>=0.5": (d.r - d.rp) >= 0.5}
        for k, m in groups.items():
            s = d[m]
            if len(s) < 8: continue
            mm, t, n, J = tc(s.ex, s.day)
            res.append(dict(h=h, grp=k, mean_ex=mm, t=t, n=n, days=J, strength=s.z.mean()))
    out["groups"] = pd.DataFrame(res)
    # quintiles of today's rank, h=1 and 3
    q = []
    for h in [1, 3, 5]:
        d = df[df.h == h].copy()
        d["q"] = pd.cut(d.r, [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01], labels=[1, 2, 3, 4, 5])
        for k, s in d.groupby("q", observed=True):
            mm, t, n, J = tc(s.ex, s.day)
            q.append(dict(h=h, q=k, mean_ex=mm, t=t, n=n, strength=s.z.mean()))
    out["rank_quintiles"] = pd.DataFrame(q)
    # collapse / big drop at h=3 and h=1 by trend, agitation, coin, year
    for h in [1, 3]:
        d = df[df.h == h]
        s = d[(d.rp - d.r) >= 0.5]
        for key in ["trend", "agit", "year", "coin"]:
            g = []
            for k, sub in s.groupby(key):
                if len(sub) < 8: continue
                mm, t, n, J = tc(sub.ex, sub.day)
                g.append(dict(k=k, mean_ex=mm, t=t, n=n, strength=sub.z.mean()))
            out[f"drop_h{h}_by_{key}"] = pd.DataFrame(g)
    # bottom fifth today by trend x side at h=3
    d = df[df.h == 3]
    g = []
    for key in ["trend", "agit"]:
        for k, sub in d[d.r <= 0.2].groupby(key):
            mm, t, n, J = tc(sub.ex, sub.day)
            g.append(dict(key=key, k=k, grp="bottom5", mean_ex=mm, t=t, n=n))
        for k, sub in d[d.r >= 0.8].groupby(key):
            mm, t, n, J = tc(sub.ex, sub.day)
            g.append(dict(key=key, k=k, grp="top5", mean_ex=mm, t=t, n=n))
    out["extremes_h3_by_regime"] = pd.DataFrame(g)
    return out
