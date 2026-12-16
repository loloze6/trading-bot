def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3, 5, 10, 20]
    means = {}
    rows = []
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
            for L in [5, 10, 20, 30]:
                d[f"s{L}"] = (v * down).rolling(L).sum() / v.rolling(L).sum()
            d["shift10"] = d["s10"] - d["s10"].shift(10)
            d["shift_vs30"] = d["s10"] - ((v * down).rolling(30).sum() - (v * down).rolling(10).sum()) / (v.rolling(30).sum() - v.rolling(10).sum())
            d["ret10"] = c / c.shift(10) - 1
            d["dist200"] = c / c.rolling(100, min_periods=50).mean() - 1
            d["rc"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["day"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
            for h in H:
                fwd = c.shift(-h) / c - 1
                grid = ((np.arange(len(d)) % h) == 0) & fwd.notna().values & d["rc"].values
                sub = d[grid].copy()
                sub["fwd"] = fwd[grid]
                sub["exs"] = -(sub["fwd"] - means[(coin, h)])
                sub["h"] = h; sub["coin"] = coin
                rows.append(sub[["coin", "h", "day", "s5", "s10", "s20", "s30", "shift10", "shift_vs30", "ret10", "dist200", "fwd", "exs"]])
    A = pd.concat(rows)
    out = {}
    res = []
    for h in H:
        s = A[A.h == h]
        for col in ["s5", "s10", "s20", "s30", "shift10", "shift_vs30"]:
            g = s.dropna(subset=[col])
            if len(g) < 15: continue
            r = stats.spearmanr(g[col], g.exs)[0]
            top = g[g[col] >= g[col].quantile(2/3)]
            res.append(dict(h=h, var=col, n=len(g), rho=round(r, 3),
                            top3_n=len(top), top3_rawfwd=round(top.fwd.mean()*100, 2),
                            top3_exs=round(top.exs.mean()*100, 2),
                            top3_t=round(top.exs.mean()/top.exs.std()*np.sqrt(len(top)), 2),
                            top3_share_fall=round((top.fwd < 0).mean(), 3)))
    out["vars"] = pd.DataFrame(res)
    # top tercile s10 split by ret10 sign and by dist200 half
    sp = []
    for h in [5, 10, 20]:
        s = A[A.h == h].dropna(subset=["s10", "ret10"])
        thr = s.s10.quantile(2/3)
        for lab, m in [("ret10_up", s.ret10 > 0), ("ret10_down", s.ret10 <= 0)]:
            for tl, tm in [("top", s.s10 >= thr), ("rest", s.s10 < thr)]:
                g = s[m & tm]
                if len(g) < 5: continue
                sp.append(dict(h=h, ret10=lab, s10=tl, n=len(g), rawfwd=round(g.fwd.mean()*100, 2),
                               exs=round(g.exs.mean()*100, 2), t=round(g.exs.mean()/g.exs.std()*np.sqrt(len(g)), 2)))
        s2 = s.dropna(subset=["dist200"]); med = s2.dist200.median()
        for lab, m in [("stretched", s2.dist200 > med), ("near_mean", s2.dist200 <= med)]:
            g = s2[m]
            sp.append(dict(h=h, ret10=lab, s10="rho", n=len(g), rawfwd=round(g.fwd.mean()*100, 2),
                           exs=round(stats.spearmanr(g.s10, g.exs)[0], 3), t=np.nan))
    out["splits"] = pd.DataFrame(sp)
    # shift_vs30 by coin, h=10 and 5
    cc = []
    for h in [5, 10]:
        s = A[A.h == h].dropna(subset=["shift_vs30"])
        for coin, g in s.groupby("coin"):
            if len(g) < 8: continue
            cc.append(dict(h=h, coin=coin, n=len(g), rho_shift=round(stats.spearmanr(g.shift_vs30, g.exs)[0], 3),
                           rho_s20=round(stats.spearmanr(g.s20, g.exs)[0], 3)))
    out["coin_shift"] = pd.DataFrame(cc)
    # book: trades summary by coin
    tr = []
    for coin, wins in data["trades"].items():
        t = pd.concat([x for x in wins.values() if len(x)]) if any(len(x) for x in wins.values()) else None
        if t is None: continue
        tr.append(dict(coin=coin, n=len(t), mean_net=round(t.net_profit_loss_percent.mean(), 3),
                       share_win=round((t.net_profit_loss_percent > 0).mean(), 3)))
    out["trades"] = pd.DataFrame(tr)
    return out
