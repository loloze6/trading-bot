def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            n = len(b)
            r1 = c / c.shift(1) - 1
            rng = (hi - lo).replace(0, np.nan)
            cl = (c - lo) / rng
            vol20 = r1.rolling(20).std()
            low30 = lo.shift(1).rolling(30, min_periods=30).min()
            d = dict(coin=coin, win=w, day=pd.to_datetime(b["timestamp"]).dt.floor("D"),
                     r1=r1, z1=r1 / vol20.shift(1), cl=cl, pos=np.arange(n),
                     pierce=(lo < low30) & (c >= low30),
                     fa=(b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"))
            for h in [1, 2, 3, 5]:
                d["f%d" % h] = c.shift(-h) / c - 1
            rows.append(pd.DataFrame(d))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def clus_t(x, val):
        s = x.groupby("day")[val].sum()
        m = x[val].mean()
        se = np.sqrt((s - s.mean() * 0).pow(2).sum() - 0) if False else None
        # cluster t: mean of deviations, cluster-summed
        dev = x[val] - m
        cs = dev.groupby(x["day"]).sum()
        se = np.sqrt((cs ** 2).sum()) / len(x)
        return m, m / se, x["day"].nunique()
    res = []
    for h in [1, 2, 3, 5]:
        g = A[(A.pos % h == 0) & A["f%d" % h].notna()]
        drift = g.groupby("coin")["f%d" % h].mean()
        usual = g.groupby("coin")["f%d" % h].std()
        F = g[g.fa].copy()
        F["u"] = F["f%d" % h] - F.coin.map(drift)
        F["s"] = F["u"] / F.coin.map(usual)
        for name, mask in [("z1_low_q", F.z1 <= F.z1.quantile(0.2)), ("z1_high_q", F.z1 >= F.z1.quantile(0.8)),
                           ("cl_low_q", F.cl <= F.cl.quantile(0.2)), ("cl_high_q", F.cl >= F.cl.quantile(0.8)),
                           ("down_lowclose", (F.r1 < 0) & (F.cl < 0.3)), ("down_highclose", (F.r1 < 0) & (F.cl > 0.7)),
                           ("up_highclose", (F.r1 > 0) & (F.cl > 0.7)), ("all", F.u.notna())]:
            x = F[mask & F.u.notna()]
            if len(x) > 5:
                m, t, nd = clus_t(x, "u")
                res.append(dict(h=h, grp=name, n=len(x), days=nd, unus=m, t_day=t, strength=x.s.mean()))
    out["fa_groups_by_horizon"] = pd.DataFrame(res)
    # graded: rank corr of z1 with next-day unusual move, per window
    g = A[A.f1.notna()]
    drift = g.groupby("coin")["f1"].mean()
    F = g[g.fa].copy(); F["u"] = F.f1 - F.coin.map(drift)
    F = F.dropna(subset=["z1", "u"])
    out["spearman_z1_u1_all"] = "rho=%.3f p=%.4f n=%d" % stats.spearmanr(F.z1, F.u)[:2] + (len(F),)[0:0] if False else "rho=%.3f p=%.4f n=%d" % (stats.spearmanr(F.z1, F.u)[0], stats.spearmanr(F.z1, F.u)[1], len(F))
    F["neg"] = (-F.z1).clip(lower=0)
    out["by_window_falldays"] = F[F.z1 < -1].groupby("win").agg(n=("u", "size"), unus=("u", "mean"))
    out["by_coin_falldays"] = F[F.z1 < -1].groupby("coin").agg(n=("u", "size"), unus=("u", "mean"))
    F["zb"] = pd.cut(F.z1, [-99, -2, -1, -0.5, 0, 0.5, 1, 2, 99])
    out["z1_bins_1d"] = F.groupby("zb").agg(n=("u", "size"), unus=("u", "mean"),
                                            t=("u", lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan))
    # close location within fall days only
    D = F[F.z1 < -0.5].copy()
    D["cb"] = pd.qcut(D.cl.rank(method="first"), 3, labels=False)
    out["falldays_by_closeloc_1d"] = D.groupby("cb").agg(n=("u", "size"), cl=("cl", "mean"), unus=("u", "mean"),
                                                        t=("u", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    out["fa_pierce_days"] = int(F.pierce.sum())
    out["fa_pierce_1d"] = F[F.pierce].u.describe()
    return out
