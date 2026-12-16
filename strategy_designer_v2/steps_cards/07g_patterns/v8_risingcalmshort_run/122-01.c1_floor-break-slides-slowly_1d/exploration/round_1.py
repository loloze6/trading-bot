def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for H in (5, 10, 20):
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c, h, l, o, v = b["close"], b["high"], b["low"], b["open"], b["volume"]
            f = pd.DataFrame({"coin": coin, "win": w})
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["low_brk"] = c / l.shift(1).rolling(20).min() - 1
            f["hi_dist"] = c / h.rolling(20).max() - 1
            f["r1"] = c.pct_change()
            f["r5"] = c.pct_change(5)
            f["r20"] = c.pct_change(20)
            f["r60"] = c.pct_change(60)
            rng = (h - l) / c
            f["range_rel"] = rng / rng.shift(1).rolling(20).mean()
            f["clv"] = (c - l) / (h - l).replace(0, np.nan)
            f["vol_rel"] = v / v.shift(1).rolling(20).mean()
            sd = c.pct_change().rolling(20).std()
            f["sd_rel"] = sd / c.pct_change().rolling(90).std()
            f["r5z"] = f["r5"] / (sd * np.sqrt(5))
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["pos"] = np.arange(len(b))
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for H in (5, 10, 20):
                fr = c.shift(-H) / c - 1
                f[f"u{H}"] = -(fr - drift[(coin, H)])  # short-direction unusual move
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df.rc]
    out["rc_bars"] = len(rc)
    feats = ["low_brk", "hi_dist", "r1", "r5", "r20", "r60", "range_rel", "clv", "vol_rel", "sd_rel", "r5z"]
    res = []
    for H in (5, 10, 20):
        g = rc[(rc.pos % H == 0)].dropna(subset=[f"u{H}"])
        for ft in feats:
            gg = g.dropna(subset=[ft])
            if len(gg) < 30: continue
            rho, p = stats.spearmanr(gg[ft], gg[f"u{H}"])
            q = pd.qcut(gg[ft].rank(method="first"), 5, labels=False)
            m = gg.groupby(q)[f"u{H}"].mean()
            lo, hi = gg[q == 0][f"u{H}"], gg[q == 4][f"u{H}"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append({"H": H, "feat": ft, "n": len(gg), "rho": round(rho, 3), "p": round(p, 4),
                        "q1": round(m.iloc[0]*100, 2), "q3": round(m.iloc[2]*100, 2), "q5": round(m.iloc[4]*100, 2), "t_q5_q1": round(t, 2)})
    out["feature_vs_short_unusual"] = pd.DataFrame(res)
    wdres = []
    for H in (5,):
        g = rc[(rc.pos % H == 0)].dropna(subset=[f"u{H}"])
    g1 = rc.dropna(subset=["r1"]).copy()
    g1["nx"] = -(df.loc[g1.index + 1, "r1"].values if True else 0)
    # next-day short return by weekday on rc bars (same window only)
    nxt = df.groupby(["coin", "win"])["r1"].shift(-1)
    rc2 = rc.assign(nx=-nxt.loc[rc.index]).dropna(subset=["nx"])
    out["next_day_short_by_weekday_pct"] = rc2.groupby("wd")["nx"].agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["rc_share_by_coin"] = rc.groupby("coin").size()
    # book: days of regime
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            d = d.copy(); d["win"] = w; d["coin"] = coin
            br.append(d)
    dd = pd.concat(br, ignore_index=True)
    out["book_daily_mean_bps_by_win"] = dd.groupby("win")["book_return"].agg(["count", lambda s: s.mean()*1e4]).round(2)
    return out
