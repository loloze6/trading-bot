def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (3, 5):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            ret3 = c / c.shift(3) - 1
            sc = ret3 / (sd * np.sqrt(3))
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                d = dict(coin=coin, win=w, pos=i, sc=sc.iloc[i], ra=bool(ra.iloc[i]),
                         fc=b["forecast"].iloc[i], day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                         year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                for h in (3, 5):
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)] if i + h < n else np.nan
                    d[f"t{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows).dropna(subset=["sc"])
    ra = df[df.ra]
    out = {}
    def dct(x, days):
        # day clustered t
        dev = x - x.mean()
        s = dev.groupby(days.values).sum()
        D = len(s); n = len(x)
        if D < 3: return np.nan
        se = np.sqrt(D / (D - 1) * (s ** 2).sum()) / n
        return x.mean() / se
    res = []
    for h in (3, 5):
        g = ra[ra.pos % h == 0].dropna(subset=[f"f{h}"])
        for name, m in [("sc<=0", g.sc <= 0), ("0<sc<=1", (g.sc > 0) & (g.sc <= 1)), ("sc>1", g.sc > 1), ("sc>0", g.sc > 0), ("fc>0", g.fc > 0)]:
            x = g.loc[m, f"f{h}"]
            res.append(dict(h=h, grp=name, n=len(x), days=g.loc[m, "day"].nunique(), mean_ex=x.mean(),
                            mean_tot=g.loc[m, f"t{h}"].mean(), t_day=dct(x, g.loc[m, "day"])))
    out["groups"] = pd.DataFrame(res)
    g = ra[ra.pos % 3 == 0].dropna(subset=["f3"])
    out["fc_vs_sc_corr"] = float(g[["fc", "sc"]].corr().iloc[0, 1])
    out["fc_pos_share_with_sc_le_1"] = float(((g.fc > 0) & (g.sc <= 1)).sum() / max((g.fc > 0).sum(), 1))
    gp = g[g.sc > 0]
    out["h3_sc_gt1_by_coin"] = g[g.sc > 1].groupby("coin")["f3"].agg(["count", "mean"])
    out["h3_sc_gt1_by_year"] = g[g.sc > 1].groupby("year")["f3"].agg(["count", "mean"])
    # slope with alternate grid offsets for robustness
    sl = []
    for off in (0, 1, 2):
        gg = ra[(ra.pos % 3 == off) & (ra.sc > 0)].dropna(subset=["f3"])
        lr = stats.linregress(gg.sc, gg.f3)
        x1 = gg[gg.sc > 1].f3
        sl.append(dict(offset=off, n=len(gg), slope=lr.slope, t=lr.slope / lr.stderr, n_gt1=len(x1), mean_gt1=x1.mean()))
    out["h3_offsets"] = pd.DataFrame(sl)
    # forecast-quantile in regime
    gf = g[g.fc > 0].copy()
    gf["q"] = pd.qcut(gf.fc.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["h3_by_fc_tercile"] = gf.groupby("q", observed=True).agg(n=("f3", "size"), mean=("f3", "mean"), sc=("sc", "mean"))
    return out
