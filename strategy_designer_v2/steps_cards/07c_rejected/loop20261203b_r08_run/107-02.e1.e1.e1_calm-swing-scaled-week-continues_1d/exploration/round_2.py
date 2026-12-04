def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    hold = {}
    rows = []
    for coin, wins in data["bars"].items():
        for H in (5, 10, 20):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd60 = r.rolling(60, min_periods=40).std()
            feats = {}
            for L in (5, 10, 20):
                feats["sc%d" % L] = (c / c.shift(L) - 1) / sd60
            up = (r > 0).astype(float).where(r.notna())
            feats["up10"] = up.rolling(10, min_periods=10).mean()
            feats["up20"] = up.rolling(20, min_periods=20).mean()
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for H in (5, 10, 20):
                fwd = c.shift(-H) / c - 1
                for off in range(H):
                    for i in range(off, len(c) - H, H):
                        if not inreg.iloc[i]:
                            continue
                        d = dict(coin=coin, win=w, H=H, off=off, ex=fwd.iloc[i] - hold[(coin, H)],
                                 tot=fwd.iloc[i], day=i)
                        for k, v in feats.items():
                            d[k] = v.iloc[i]
                        rows.append(d)
    d = pd.DataFrame(rows).dropna()
    # spearman per offset, summarised: how many offsets positive, mean rho
    tab = []
    for H in (5, 10, 20):
        for v in ("sc5", "sc10", "sc20", "up10", "up20"):
            rhos = []
            for off, g in d[d.H == H].groupby("off"):
                if len(g) > 8:
                    rhos.append(stats.spearmanr(g[v], g["ex"])[0])
            rhos = np.array(rhos)
            tab.append(dict(H=H, var=v, offsets=len(rhos), mean_rho=np.nanmean(rhos),
                            share_pos=np.mean(rhos > 0), min_rho=np.nanmin(rhos), max_rho=np.nanmax(rhos)))
    out["rho_across_grid_offsets"] = pd.DataFrame(tab)
    # pooled over offsets at H10 (overlapping; descriptive only): quintiles of sc5 among sc5>0 and all
    g = d[d.H == 10].copy()
    g["q"] = pd.qcut(g["sc5"], 5, labels=False)
    out["H10_sc5_quintile_pooled_offsets"] = g.groupby("q").agg(n=("ex", "size"), sc5=("sc5", "mean"),
                                                                 mean_ex=("ex", "mean"), mean_tot=("tot", "mean"))
    g2 = d[d.H == 20].copy()
    g2["q"] = pd.qcut(g2["sc5"], 5, labels=False)
    out["H20_sc5_quintile_pooled_offsets"] = g2.groupby("q").agg(n=("ex", "size"), sc5=("sc5", "mean"),
                                                                  mean_ex=("ex", "mean"), mean_tot=("tot", "mean"))
    # by coin: top vs bottom half sc5 at H10 pooled
    g["top"] = g["sc5"] > g["sc5"].median()
    out["H10_coin_top_minus_bottom"] = g.groupby(["coin", "top"])["ex"].mean().unstack()
    # up20 within sc20 terciles at H10 (steady vs jumpy at same rise)
    g["t_sc20"] = pd.qcut(g["sc20"], 3, labels=False)
    g["hi_up"] = g.groupby("t_sc20")["up20"].transform(lambda s: s > s.median())
    out["H10_up20_within_sc20_tercile"] = g.groupby(["t_sc20", "hi_up"])["ex"].agg(["size", "mean"]).unstack()
    # negative scaled week (forecast 0) vs positive
    g["pos"] = g["sc5"] > 0
    out["H10_sc5_pos_vs_neg"] = g.groupby("pos")["ex"].agg(["size", "mean"])
    return out
