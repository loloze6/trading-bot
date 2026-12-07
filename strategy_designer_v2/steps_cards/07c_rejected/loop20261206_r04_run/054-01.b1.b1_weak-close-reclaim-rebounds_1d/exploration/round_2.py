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
            clv = (b["close"] - b["low"]) / rng
            pierce = b["low"] < low30
            reclaim = pierce & (b["close"] >= low30)
            broke = pierce & (b["close"] < low30)
            depth = (low30 - b["low"]) / low30
            ret1 = b["close"].pct_change()
            r10past = b["close"] / b["close"].shift(10) - 1
            r30past = b["close"] / b["close"].shift(30) - 1
            wid = rng / b["close"]
            wid_rel = wid / wid.shift(1).rolling(30, min_periods=20).mean()
            yr = pd.to_datetime(b["timestamp"]).dt.year
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for i in range(n):
                d = dict(coin=coin, w=w, i=i, fa=bool(fa[i]), reclaim=bool(reclaim[i]), broke=bool(broke[i]),
                         clv=clv[i], depth=depth[i], ret1=ret1[i], r10past=r10past[i], r30past=r30past[i],
                         wid_rel=wid_rel[i], year=yr[i], day=day[i])
                for h in H:
                    d[f"f{h}"] = b["close"].iloc[i + h] / b["close"].iloc[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    fa = df[df.fa]
    out["counts"] = pd.Series({"fa_days": len(fa), "fa_reclaim": int(fa.reclaim.sum()), "fa_broke": int(fa.broke.sum()),
                               "all_reclaim": int(df.reclaim.sum()), "coins_fa": fa.coin.nunique()})
    def dedupe(sub, h):
        s = sub.dropna(subset=[f"f{h}"]).copy()
        s["cell"] = s.i // h
        return s.groupby(["coin", "w", "cell"]).first().reset_index()
    def tbin(x, k=3, labels=None):
        return pd.qcut(x.rank(method="first"), k, labels=labels)
    def onet(s):
        return s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan
    tab = []
    for h in H:
        base = fa[(fa.i % h == 0)].dropna(subset=[f"f{h}"])[f"f{h}"]
        for name, m in [("reclaim", fa.reclaim), ("broke", fa.broke), ("any_pierce", fa.reclaim | fa.broke)]:
            c = dedupe(fa[m], h)[f"f{h}"]
            t = stats.ttest_ind(c, base, equal_var=False).statistic if len(c) > 2 else np.nan
            tab.append(dict(h=h, grp=name, n=len(c), mean=c.mean(), median=c.median(), base=base.mean(), nb=len(base),
                            diff=c.mean() - base.mean(), welch_t=t, share_up=(c > 0).mean()))
    out["horizons"] = pd.DataFrame(tab)
    r = fa[fa.reclaim].dropna(subset=["clv"]).copy()
    r["clv_bin"] = tbin(r.clv, 3, ["near_low", "mid", "near_high"])
    r["depth_bin"] = tbin(r.depth, 3, ["shallow", "mid", "deep"])
    r["past10_bin"] = tbin(r.r10past.fillna(0), 3, ["fell_most", "mid", "fell_least"])
    r["wid_bin"] = tbin(r.wid_rel.fillna(1), 3, ["narrow", "mid", "wide"])
    g = []
    for h in [3, 5, 10, 20]:
        dd = dedupe(r, h)
        for col in ["clv_bin", "depth_bin", "past10_bin", "wid_bin"]:
            for k, s in dd.groupby(col, observed=True)[f"f{h}"]:
                g.append(dict(h=h, by=col, bin=k, n=len(s), mean=s.mean(), t=onet(s)))
    out["reclaim_bins"] = pd.DataFrame(g)
    d10 = dedupe(r, 10)
    out["reclaim_10d_by_coin"] = d10.groupby("coin")["f10"].agg(["count", "mean"])
    out["reclaim_10d_by_year"] = d10.groupby("year")["f10"].agg(["count", "mean"])
    out["base_10d_by_year"] = fa[fa.i % 10 == 0].groupby("year")["f10"].agg(["count", "mean"])
    out["reclaim_10d_by_window"] = d10.groupby("w")["f10"].agg(["count", "mean"])
    cs = {}
    for c in ["clv", "depth", "r10past", "r30past", "wid_rel", "ret1"]:
        x = d10[[c, "f10"]].dropna()
        cs[c] = stats.spearmanr(x[c], x["f10"]).correlation if len(x) > 5 else np.nan
    out["reclaim_spearman_f10"] = pd.Series(cs)
    # per-day t of reclaim minus base drift
    drift = fa[fa.i % 10 == 0]["f10"].mean()
    dd = d10.copy(); dd["dev"] = dd.f10 - drift
    pdays = dd.groupby("day")["dev"].sum()
    out["reclaim10_perday"] = pd.Series({"days": len(pdays), "t_perday": onet(pdays)})
    bk = fa[fa.broke].dropna(subset=["clv"]).copy()
    bk["clv_bin"] = tbin(bk.clv, 3, ["near_low", "mid", "near_high"])
    bk["depth_bin"] = tbin(bk.depth, 3, ["shallow", "mid", "deep"])
    gb = []
    for h in [3, 10, 20]:
        dd2 = dedupe(bk, h)
        for col in ["clv_bin", "depth_bin"]:
            for k, s in dd2.groupby(col, observed=True)[f"f{h}"]:
                gb.append(dict(h=h, by=col, bin=k, n=len(s), mean=s.mean(), t=onet(s)))
    out["broke_bins"] = pd.DataFrame(gb)
    # all fa days: next-10d by past-10d return terciles and by close location (context)
    fg = fa[fa.i % 10 == 0].dropna(subset=["f10", "r10past", "clv"]).copy()
    fg["p10"] = tbin(fg.r10past, 3, ["fell_most", "mid", "fell_least"])
    fg["cl"] = tbin(fg.clv, 3, ["near_low", "mid", "near_high"])
    out["fa_grid_by_past10"] = fg.groupby("p10", observed=True)["f10"].agg(["count", "mean", onet])
    out["fa_grid_by_clv"] = fg.groupby("cl", observed=True)["f10"].agg(["count", "mean", onet])
    return out
