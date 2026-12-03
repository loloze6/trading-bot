def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, h_, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = h_ - l
            ar = rng.rolling(20, min_periods=20).mean()
            sh = (np.minimum(o, c) - l) / ar
            lo20 = l.shift(1).rolling(20, min_periods=20).min()
            hi20 = h_.shift(1).rolling(20, min_periods=20).max()
            pos = (c - lo20) / (hi20 - lo20)
            pierce = (lo20 - l) / ar
            ret5 = c / c.shift(5) - 1
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            n = len(b)
            for hh in H:
                fwd = c.shift(-hh) / c - 1
                for i in range(n - hh):
                    if not cc.iloc[i] or pd.isna(sh.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=hh, i=i, ret=fwd.iloc[i], sh=sh.iloc[i],
                                     pos=pos.iloc[i], pierce=pierce.iloc[i], r5=ret5.iloc[i],
                                     day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    # drift: coin's mean non-overlapping h return over all windows, all bars
    drs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            for hh in H:
                idx = np.arange(0, len(c) - hh, hh)
                drs.append(pd.DataFrame(dict(coin=coin, h=hh, r=(c.iloc[idx + hh].values / c.iloc[idx].values - 1))))
    dr = pd.concat(drs).groupby(["coin", "h"])["r"].mean().rename("drift").reset_index()
    df = df.merge(dr, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]

    def summ(g):
        d = g.groupby("day")["ex"].sum(); n = len(g); D = len(d)
        t = g["ex"].mean() / (np.sqrt(d.pow(2).sum() * D / (D - 1)) / n) if D > 1 else np.nan
        return pd.Series(dict(n=n, days=D, mean_ex=g["ex"].mean(), t=t))

    out = {}
    # every long-shadow signal (non-grid), thinned: one per coin per h-bar gap
    def thin(g, hh):
        keep = []; last = {}
        for r in g.sort_values(["coin", "win", "i"]).itertuples():
            k = (r.coin, r.win)
            if k in last and r.i - last[k] < hh:
                continue
            last[k] = r.i; keep.append(r.Index)
        return g.loc[keep]
    res = []
    for hh in H:
        g = df[(df.h == hh) & (df.sh >= 0.5)]
        s = summ(thin(g, hh)); s["h"] = hh; res.append(s)
    out["cc_ls_signals_thinned_by_h"] = pd.DataFrame(res).set_index("h")
    # shadow bins at h=1,2,5 (all cc bars, thinned)
    for hh in [2, 5]:
        g = thin(df[df.h == hh], hh).copy()
        g["b"] = pd.cut(g.sh, [-0.01, 0.15, 0.3, 0.5, 0.8, 10])
        out[f"cc_h{hh}_shadow_bins"] = g.groupby("b").apply(summ)
        g["pb"] = pd.cut(g.pos, [-1, 0.2, 0.4, 0.6, 0.8, 5])
        out[f"cc_h{hh}_range_position_bins"] = g.groupby("pb").apply(summ)
        g2 = g[g.sh >= 0.3].copy()
        g2["pr"] = pd.cut(g2.pierce, [-10, 0, 10])
        out[f"cc_h{hh}_sh03_pierced_prior_low"] = g2.groupby("pr").apply(summ)
        g2["r5b"] = pd.cut(g2.r5, [-1, -0.03, 0.03, 1])
        out[f"cc_h{hh}_sh03_by_5d_return"] = g2.groupby("r5b").apply(summ)
    # book's own trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                tt = t.copy(); tt["coin"] = coin; tr.append(tt)
    if tr:
        T = pd.concat(tr)
        out["trades_summary"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"),
                                                      mean_gross=("profit_loss_percent", "mean"),
                                                      mean_net=("net_profit_loss_percent", "mean"),
                                                      mean_days=("duration_minutes", lambda x: x.mean() / 1440))
        out["trades_all"] = f"n {len(T)} gross {T.profit_loss_percent.mean():.3f} net {T.net_profit_loss_percent.mean():.3f} t_net {stats.ttest_1samp(T.net_profit_loss_percent, 0).statistic:.2f}"
    return out
