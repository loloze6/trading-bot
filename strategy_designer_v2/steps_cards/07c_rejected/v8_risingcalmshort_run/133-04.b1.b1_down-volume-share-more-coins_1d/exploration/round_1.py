def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    means = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            means[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"]; v = d["volume"]
            down = (c < c.shift(1)).astype(float)
            down_o = (c < d["open"]).astype(float)
            d["share"] = (v * down).rolling(10).sum() / v.rolling(10).sum()
            d["share_o"] = (v * down_o).rolling(10).sum() / v.rolling(10).sum()
            d["sharez"] = (d["share"] - d["share"].rolling(60, min_periods=20).mean()) / d["share"].rolling(60, min_periods=20).std()
            d["ret10"] = c / c.shift(10) - 1
            d["ret30"] = c / c.shift(30) - 1
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            d["rc"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["fc"] = d["forecast"]
            for h in H:
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(len(d)) % h) == 0
                sub = d[grid & fwd.notna().values].copy()
                sub["fwd"] = fwd[grid & fwd.notna().values]
                sub["exs"] = -(sub["fwd"] - means[(coin, h)])
                sub["h"] = h; sub["coin"] = coin; sub["w"] = w
                rows.append(sub[["coin", "w", "year", "h", "share", "share_o", "sharez", "ret10", "ret30", "rc", "fc", "fwd", "exs", "timestamp"]])
    A = pd.concat(rows)
    out = {}
    # correlation by horizon, rising calm, ret10>0 and all
    res = []
    for h in H:
        for cond in ["rc_ret10up", "rc_all", "all_bars"]:
            s = A[A.h == h]
            if cond == "rc_ret10up": s = s[s.rc & (s.ret10 > 0)]
            elif cond == "rc_all": s = s[s.rc]
            s = s.dropna(subset=["share", "exs"])
            if len(s) < 10: continue
            r, p = stats.spearmanr(s.share, s.exs)
            hi = s[s.share > s.share.median()].exs; lo = s[s.share <= s.share.median()].exs
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append(dict(h=h, cond=cond, n=len(s), spearman_share_vs_shortexs=round(r, 3),
                            mean_shortexs=round(s.exs.mean() * 100, 2), t_mean=round(s.exs.mean() / s.exs.std() * np.sqrt(len(s)), 2),
                            hi_minus_lo=round((hi.mean() - lo.mean()) * 100, 2), t_hilo=round(t, 2)))
    out["by_h"] = pd.DataFrame(res)
    # quintiles of share in rc, h in 1,5,10
    q = []
    for h in [1, 5, 10]:
        s = A[(A.h == h) & A.rc].dropna(subset=["share"]).copy()
        s["q"] = pd.qcut(s.share, 5, labels=False)
        g = s.groupby("q").agg(n=("exs", "size"), share=("share", "mean"), fwd=("fwd", "mean"), exs=("exs", "mean"))
        g["h"] = h
        q.append(g.reset_index())
    qq = pd.concat(q); qq[["share", "fwd", "exs"]] = qq[["share", "fwd", "exs"]].round(4)
    out["quint_rc"] = qq
    # by coin, h=10 and 5 in rc
    cc = []
    for h in [5, 10]:
        s = A[(A.h == h) & A.rc].dropna(subset=["share"])
        for coin, g in s.groupby("coin"):
            if len(g) < 8: continue
            cc.append(dict(h=h, coin=coin, n=len(g), rho=round(stats.spearmanr(g.share, g.exs)[0], 3), mean_exs=round(g.exs.mean() * 100, 2)))
    out["by_coin"] = pd.DataFrame(cc)
    # by year h=5 rc
    yy = []
    for h in [5, 10]:
        s = A[(A.h == h) & A.rc].dropna(subset=["share"])
        for y, g in s.groupby("year"):
            if len(g) < 8: continue
            yy.append(dict(h=h, year=y, n=len(g), rho=round(stats.spearmanr(g.share, g.exs)[0], 3), mean_exs=round(g.exs.mean() * 100, 2)))
    out["by_year"] = pd.DataFrame(yy)
    # open-based share and z-share, rc
    oo = []
    for h in [1, 3, 5, 10, 20]:
        s = A[(A.h == h) & A.rc]
        for col in ["share_o", "sharez", "ret10", "ret30"]:
            g = s.dropna(subset=[col])
            oo.append(dict(h=h, var=col, n=len(g), rho_vs_shortexs=round(stats.spearmanr(g[col], g.exs)[0], 3)))
    out["other_vars_rc"] = pd.DataFrame(oo)
    return out
