def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            low30 = b["low"].shift(1).rolling(30, min_periods=30).min()
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (b["close"] - b["low"]) / rng  # 0 at low, 1 at high
            pierce = b["low"] < low30
            reclaim = pierce & (b["close"] >= low30)
            broke = pierce & (b["close"] < low30)
            depth = (low30 - b["low"]) / low30
            ret1 = b["close"].pct_change()
            r10past = b["close"] / b["close"].shift(10) - 1
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for i in range(n):
                d = dict(coin=coin, w=w, i=i, fa=bool(fa[i]), reclaim=bool(reclaim[i]), broke=bool(broke[i]),
                         clv=clv[i], depth=depth[i], ret1=ret1[i], r10past=r10past[i], year=yr[i])
                for h in H:
                    d[f"f{h}"] = b["close"].iloc[i + h] / b["close"].iloc[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    fa = df[df.fa]
    out["counts"] = pd.Series({"fa_days": len(fa), "fa_reclaim": int(fa.reclaim.sum()), "fa_broke": int(fa.broke.sum()),
                               "all_reclaim": int(df.reclaim.sum())})
    def dedupe(sub, h):
        s = sub.dropna(subset=[f"f{h}"]).copy()
        s["cell"] = s.i // h
        return s.groupby(["coin", "w", "cell"]).first().reset_index()
    tab = []
    for h in H:
        base = fa[(fa.i % h == 0)].dropna(subset=[f"f{h}"])[f"f{h}"]
        for name, m in [("reclaim", fa.reclaim), ("broke", fa.broke)]:
            c = dedupe(fa[m], h)[f"f{h}"]
            t = stats.ttest_ind(c, base, equal_var=False).statistic if len(c) > 2 else np.nan
            tab.append(dict(h=h, grp=name, n=len(c), mean=c.mean(), base=base.mean(), nb=len(base),
                            diff=c.mean() - base.mean(), welch_t=t, share_up=(c > 0).mean()))
    out["horizons"] = pd.DataFrame(tab)
    # reclaim by close location terciles, 10d and 3d
    r = fa[fa.reclaim].copy()
    r["clv_bin"] = pd.qcut(r.clv, 3, labels=["near_low", "mid", "near_high"])
    r["depth_bin"] = pd.qcut(r.depth, 3, labels=["shallow", "mid", "deep"])
    g = []
    for h in [3, 5, 10, 20]:
        dd = dedupe(r, h)
        for col in ["clv_bin", "depth_bin"]:
            for k, s in dd.groupby(col)[f"f{h}"]:
                g.append(dict(h=h, by=col, bin=k, n=len(s), mean=s.mean(),
                              t=s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan))
    out["reclaim_bins"] = pd.DataFrame(g)
    d10 = dedupe(r, 10)
    out["reclaim_10d_by_coin"] = d10.groupby("coin")["f10"].agg(["count", "mean"])
    out["reclaim_10d_by_year"] = d10.groupby("year")["f10"].agg(["count", "mean"])
    out["base_10d_by_year"] = fa[fa.i % 10 == 0].groupby("year")["f10"].agg(["count", "mean"])
    out["corr_clv_f10"] = float(d10[["clv", "f10"]].corr().iloc[0, 1])
    out["corr_depth_f10"] = float(d10[["depth", "f10"]].corr().iloc[0, 1])
    # broke events by close location
    bk = fa[fa.broke].copy()
    bk["clv_bin"] = pd.qcut(bk.clv, 3, labels=["near_low", "mid", "near_high"])
    gb = []
    for h in [3, 10]:
        dd = dedupe(bk, h)
        for k, s in dd.groupby("clv_bin")[f"f{h}"]:
            gb.append(dict(h=h, bin=k, n=len(s), mean=s.mean(), t=s.mean() / (s.std() / np.sqrt(len(s)))))
    out["broke_bins"] = pd.DataFrame(gb)
    return out
