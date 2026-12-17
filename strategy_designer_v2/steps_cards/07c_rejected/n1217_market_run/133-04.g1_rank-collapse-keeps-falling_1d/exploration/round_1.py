def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = b["coin_rank"].values.astype(float)
            rp = np.r_[np.nan, r[:-1]]
            n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4],
                                     r=r[i], rp=rp[i],
                                     fwd=c[i + h] / c[i] - 1,
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     z=(c[i + h] / c[i] - 1 - drift[(coin, h)]) / usual[(coin, h)],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["r"])

    def tclust(s, day):
        g = s.groupby(day).sum()
        n = len(s)
        J = len(g)
        m = s.mean()
        dev = (s - m).groupby(day).sum()
        se = np.sqrt((dev ** 2).sum() * J / (J - 1)) / n if J > 1 else np.nan
        return m, m / se if se else np.nan, n, J

    out = {}
    out["rank_desc"] = df[df.h == 1]["r"].describe()
    # situation: collapse top->bottom; mirror bottom->top
    res = []
    for h in H:
        d = df[df.h == h].dropna(subset=["rp"])
        groups = {
            "collapse": (d.r <= -0.3) & (d.rp >= 0.3),
            "jump": (d.r >= 0.3) & (d.rp <= -0.3),
            "today_bottom5th": d.r <= -0.3,
            "today_top5th": d.r >= 0.3,
            "today_mid": d.r.abs() < 0.3,
        }
        for k, m in groups.items():
            s = d[m]
            if len(s) < 5: continue
            mm, t, n, J = tclust(s.ex, s.day)
            res.append(dict(h=h, grp=k, mean_ex=mm, t=t, n=n, days=J, strength=s.z.mean(), mean_fwd=s.fwd.mean()))
    out["by_group_h"] = pd.DataFrame(res)
    # slope of excess on today's rank and on rank change (all bars)
    sl = []
    for h in H:
        d = df[df.h == h].dropna(subset=["rp"])
        for var in ["r", "rp"]:
            x = d[var]; y = d.z
            s = stats.linregress(x, y)
            sl.append(dict(h=h, var=var, slope=s.slope, t=s.slope / s.stderr, n=len(d)))
        x = d.rp - d.r
        s = stats.linregress(x, d.z)
        sl.append(dict(h=h, var="drop(rp-r)", slope=s.slope, t=s.slope / s.stderr, n=len(d)))
    out["slopes_z"] = pd.DataFrame(sl)
    # collapse at h=3 by trend, agitation, coin, year
    d3 = df[(df.h == 3)].dropna(subset=["rp"])
    for name, m in [("collapse", (d3.r <= -0.3) & (d3.rp >= 0.3)), ("bottom", d3.r <= -0.3)]:
        s = d3[m]
        for key in ["trend", "agit", "coin", "year"]:
            g = []
            for k, sub in s.groupby(key):
                if len(sub) < 8: continue
                mm, t, n, J = tclust(sub.ex, sub.day)
                g.append(dict(k=k, mean_ex=mm, t=t, n=n))
            out[f"{name}_h3_by_{key}"] = pd.DataFrame(g)
    return out
