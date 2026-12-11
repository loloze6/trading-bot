def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi = b["high"].values; c = b["close"].values
            n = len(b)
            lhs = pd.Series(np.r_[np.nan, (hi[1:] < hi[:-1]).astype(float)])
            cnt5 = lhs.rolling(5).sum().values
            cnt10 = lhs.rolling(10).sum().values
            cnt20 = lhs.rolling(20).sum().values
            # longest current streak of lower highs
            streak = np.zeros(n); s = 0
            for k in range(n):
                s = s + 1 if lhs.iloc[k] == 1 else 0
                streak[k] = s
            hi20 = pd.Series(hi).rolling(20).max().values
            fc = b["forecast"].values
            fa_arr = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            for h in (7, 14):
                for off in range(h):
                    for i in range(off, n - h, h):
                        if not fa_arr[i]:
                            continue
                        rows.append(dict(coin=coin, win=w, h=h, off=off,
                            year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                            cnt5=cnt5[i], cnt10=cnt10[i], cnt20=cnt20[i], streak=streak[i],
                            dist_hi20=c[i] / hi20[i] - 1 if not np.isnan(hi20[i]) else np.nan,
                            absfc=abs(fc[i]),
                            fut=c[i + h] / c[i] - 1, fut1=c[i + 1] / c[i] - 1,
                            fut2=c[i + h] / c[i + 1] - 1))
    d = pd.DataFrame(rows)
    out = {}
    # drift: coin mean h-return over all its bars in grid offset 0 (all regimes) approximated by in-data mean
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (7, 14):
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                rr += [c[i + h] / c[i] - 1 for i in range(0, len(c) - h, h)]
            drift[(coin, h)] = np.mean(rr)
    d["drift"] = [drift[(a, h)] for a, h in zip(d.coin, d.h)]
    d["su"] = -(d.fut - d.drift)
    d["su2"] = -d.fut2
    res = {}
    for h in (7, 14):
        for var in ("cnt5", "cnt10", "cnt20", "streak", "dist_hi20", "absfc"):
            slopes = []; ts = []; ns = []
            for off in range(h):
                g = d[(d.h == h) & (d.off == off)].dropna(subset=[var, "su"])
                if len(g) < 10 or g[var].std() == 0:
                    continue
                r = stats.linregress(g[var], g.su)
                slopes.append(r.slope); ts.append(r.slope / r.stderr); ns.append(len(g))
            res[f"h{h}_{var}"] = f"mean slope {np.mean(slopes):.4f}; mean t {np.mean(ts):.2f}; min t {np.min(ts):.2f}; max t {np.max(ts):.2f}; n/offset {np.mean(ns):.0f}"
    out["slopes_by_offset"] = pd.Series(res)
    g7 = d[(d.h == 7)].dropna(subset=["cnt10"]).copy()
    g7["cb"] = pd.cut(g7.cnt10, [-1, 3, 4, 5, 6, 10])
    out["h7_cnt10_bins_all_offsets"] = g7.groupby("cb", observed=True).agg(n=("su", "size"), su=("su", "mean"), fut1=("fut1", "mean"), fut2=("fut2", "mean"))
    g7["db"] = pd.qcut(g7.dist_hi20, 4)
    out["h7_dist_hi20_bins"] = g7.groupby("db", observed=True).agg(n=("su", "size"), su=("su", "mean"), fut=("fut", "mean"))
    g7["sb"] = pd.cut(g7.streak, [-1, 0, 1, 2, 20])
    out["h7_streak_bins"] = g7.groupby("sb", observed=True).agg(n=("su", "size"), su=("su", "mean"), fut=("fut", "mean"))
    out["h7_cnt10_by_coin_r"] = g7.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "r": stats.pearsonr(g.cnt10, g.su)[0] if len(g) > 5 else np.nan}))
    out["h7_cnt10_by_year_r"] = g7.groupby("year").apply(lambda g: pd.Series({"n": len(g), "r": stats.pearsonr(g.cnt10, g.su)[0] if len(g) > 5 else np.nan, "mean_fut": g.fut.mean()}))
    out["corr_absfc_cnt10"] = float(np.corrcoef(g7.absfc, g7.cnt10)[0, 1])
    out["share_absfc_zero"] = float((g7.absfc == 0).mean())
    return out
