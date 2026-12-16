def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    drift = {}
    sdH = {}
    for H in (2, 5, 10, 20):
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                if len(c) <= H: continue
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
            sdH[(coin, H)] = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            c, h, l, v = b["close"], b["high"], b["low"], b["volume"]
            f = pd.DataFrame(index=range(n))
            f["coin"] = coin; f["win"] = w
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["low_brk"] = (c / l.shift(1).rolling(20).min() - 1).values
            f["hi_dist"] = (c / h.rolling(20).max() - 1).values
            f["hi60"] = (c / h.rolling(60).max() - 1).values
            f["r1"] = c.pct_change().values
            f["r5"] = c.pct_change(5).values
            f["r20"] = c.pct_change(20).values
            f["r60"] = c.pct_change(60).values
            rng = (h - l) / c
            f["range_rel"] = (rng / rng.shift(1).rolling(20).mean()).values
            f["clv"] = ((c - l) / (h - l).replace(0, np.nan)).values
            f["vol_rel"] = (v / v.shift(1).rolling(20).mean()).values
            r = c.pct_change()
            sd = r.rolling(20).std()
            f["sd_rel"] = (sd / r.rolling(90).std()).values
            f["r5z"] = (c.pct_change(5) / (sd * np.sqrt(5))).values
            f["r20z"] = (c.pct_change(20) / (sd * np.sqrt(20))).values
            ma50 = c.rolling(50).mean()
            f["ma50d"] = (c / ma50 - 1).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["pos"] = np.arange(n)
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            f["alloc"] = b["postRebalance_current_allocation"].values
            for H in (2, 5, 10, 20):
                fr = c.shift(-H) / c - 1
                f[f"u{H}"] = (-(fr - drift[(coin, H)])).values
                f[f"s{H}"] = (-(fr - drift[(coin, H)]) / sdH[(coin, H)]).values
            f["nx"] = (-(c.shift(-1) / c - 1)).values
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df.rc]
    out["rc_bars_by_coin"] = rc.groupby("coin").size()
    feats = ["low_brk", "hi_dist", "hi60", "r1", "r5", "r20", "r60", "range_rel", "clv", "vol_rel", "sd_rel", "r5z", "r20z", "ma50d"]
    def daygroup_t(g, col):
        s = g.groupby("day")[col].sum()
        cnt = g.groupby("day")[col].count()
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(g)
        return m / se if se > 0 else np.nan
    res = []
    for H in (5, 10, 20):
        g = rc[(rc.pos % H == 0)].dropna(subset=[f"u{H}"])
        for ft in feats:
            gg = g.dropna(subset=[ft])
            if len(gg) < 40: continue
            rho, p = stats.spearmanr(gg[ft], gg[f"u{H}"])
            q = pd.qcut(gg[ft].rank(method="first"), 5, labels=False)
            m = gg.groupby(q)[f"u{H}"].mean()
            lo, hi = gg[q == 0][f"u{H}"], gg[q == 4][f"u{H}"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append({"H": H, "feat": ft, "n": len(gg), "rho": round(rho, 3), "p": round(p, 4),
                        "q1%": round(m.iloc[0]*100, 2), "q3%": round(m.iloc[2]*100, 2), "q5%": round(m.iloc[4]*100, 2),
                        "t_q5_q1": round(t, 2), "t_q1": round(daygroup_t(gg[q == 0], f"u{H}"), 2), "t_q5": round(daygroup_t(gg[q == 4], f"u{H}"), 2)})
    out["feature_vs_short_unusual"] = pd.DataFrame(res)
    # overall rc short unusual
    base = []
    for H in (2, 5, 10, 20):
        g = rc[(rc.pos % H == 0)].dropna(subset=[f"u{H}"])
        base.append({"H": H, "n": len(g), "days": g["day"].nunique(), "mean%": round(g[f"u{H}"].mean()*100, 2),
                     "strength": round(g[f"s{H}"].mean(), 3), "t_day": round(daygroup_t(g, f"u{H}"), 2)})
    out["rc_all_short_unusual"] = pd.DataFrame(base)
    # by coin and by window, H=10
    g = rc[(rc.pos % 10 == 0)].dropna(subset=["u10"])
    out["rc_u10_by_coin"] = g.groupby("coin")["u10"].agg(["count", "mean"]).round(4)
    out["rc_u10_by_win"] = g.groupby("win")["u10"].agg(["count", "mean"]).round(4)
    rcn = rc.dropna(subset=["nx"])
    out["next_day_short_by_weekday"] = rcn.groupby("wd")["nx"].agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    # positions: next-day short return when in a position vs not, in rc
    rcn = rcn.assign(inpos=rcn["alloc"].abs() > 1e-6)
    out["rc_next_day_short_by_inpos"] = rcn.groupby("inpos")["nx"].agg(["count", "mean", "std"]).round(4)
    # break cases: path after break, by low_brk depth
    brk = rc[(rc.low_brk < 0)].dropna(subset=["u20"])
    out["break_bars_count"] = len(brk)
    path = []
    for H in (2, 5, 10, 20):
        path.append({"H": H, "mean%": round(brk[f"u{H}"].mean()*100, 2), "n": brk[f"u{H}"].count()})
    out["break_path_overlapping"] = pd.DataFrame(path)
    # book days
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["win"] = w; d["coin"] = coin
            br.append(d)
    dd = pd.concat(br, ignore_index=True)
    dd = dd[dd["book_return"].abs() > 1e-9]
    out["book_active_days_by_win"] = dd.groupby("win")["book_return"].agg(["count", lambda s: s.mean()*1e4]).round(2)
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    if tr:
        T = pd.concat(tr, ignore_index=True)
        T["dur_d"] = T["duration_minutes"] / 1440
        out["trades_summary"] = T.groupby("side").agg(n=("net_profit_loss_percent", "count"), mean_net=("net_profit_loss_percent", "mean"),
                                                     med_net=("net_profit_loss_percent", "median"), win=("net_profit_loss_percent", lambda s: (s > 0).mean()),
                                                     dur=("dur_d", "mean")).round(3)
    return out
