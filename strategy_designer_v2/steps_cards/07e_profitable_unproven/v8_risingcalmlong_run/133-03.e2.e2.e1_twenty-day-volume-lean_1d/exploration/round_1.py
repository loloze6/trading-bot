def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    grid = []
    coin_mean_daily = {}
    coin_mean_h = {}
    for coin, wins in data["bars"].items():
        allr = []
        hr = {h: [] for h in (1, 5, 10, 20)}
        for w, b in wins.items():
            c = b["close"].values
            allr.append(pd.Series(c).pct_change().dropna())
            for h in hr:
                idx = np.arange(0, len(c) - h, h)
                hr[h].extend(list(c[idx + h] / c[idx] - 1))
        coin_mean_daily[coin] = pd.concat(allr).mean()
        coin_mean_h[coin] = {h: np.mean(v) for h, v in hr.items()}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            pv = b["postRebalance_total_value"].values
            tv = b["total_portfolio_value"].values
            alloc = b["postRebalance_current_allocation"].fillna(0).values
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            n = len(b)
            for t in range(n - 1):
                if not reg.iloc[t]:
                    continue
                rows.append(dict(coin=coin, w=w, yr=yr[t], alloc=alloc[t], fc=b["forecast"].iloc[t],
                                 book=tv[t + 1] / pv[t] - 1, cr=c[t + 1] / c[t] - 1,
                                 mkt=alloc[t] * coin_mean_daily[coin]))
            for h in (1, 5, 10, 20):
                for t in range(0, n - h, h):
                    if reg.iloc[t]:
                        grid.append(dict(coin=coin, w=w, h=h, fc=b["forecast"].iloc[t],
                                         ex=c[t + h] / c[t] - 1 - coin_mean_h[coin][h],
                                         tot=c[t + h] / c[t] - 1,
                                         lean=b.get("debug_info.components.updown_lean.last_history_value", pd.Series([np.nan]*n)).iloc[t]))
    d = pd.DataFrame(rows)
    g = pd.DataFrame(grid)
    d["inpos"] = d["alloc"] > 0
    out["overall"] = pd.Series(dict(n=len(d), book_mean_bps=d.book.mean()*1e4, mkt_part_bps=d.mkt.mean()*1e4,
                                    timing_bps=(d.book.mean()-d.mkt.mean())*1e4, coin_mean_bps=d.cr.mean()*1e4,
                                    share_inpos=d.inpos.mean()))
    def agg(x):
        return pd.Series(dict(n=len(x), book_bps=x.book.mean()*1e4, mkt_bps=x.mkt.mean()*1e4, coin_bps=x.cr.mean()*1e4,
                              inpos=x.inpos.mean(), book_sum=x.book.sum()))
    out["by_coin"] = d.groupby("coin").apply(agg)
    out["by_window"] = d.groupby("w").apply(agg)
    out["by_year"] = d.groupby("yr").apply(agg)
    a, bb = d[d.inpos].cr, d[~d.inpos].cr
    out["coin_next_day_in_vs_out"] = pd.Series(dict(in_mean_bps=a.mean()*1e4, n_in=len(a), out_mean_bps=bb.mean()*1e4,
                                                   n_out=len(bb), welch_t=stats.ttest_ind(a, bb, equal_var=False)[0]))
    res = []
    for h in (1, 5, 10, 20):
        x = g[g.h == h]
        p, z = x[x.fc > 0].ex, x[x.fc <= 0].ex
        res.append(dict(h=h, n_pos=len(p), pos_ex=p.mean()*100, n_zero=len(z), zero_ex=z.mean()*100,
                        t_pos_vs_zero=stats.ttest_ind(p, z, equal_var=False)[0],
                        t_all_ex=stats.ttest_1samp(x.ex, 0)[0], all_ex=x.ex.mean()*100))
    out["grid_pos_vs_zero_pct"] = pd.DataFrame(res)
    x = g[(g.h == 5)].dropna(subset=["lean"]).copy()
    x["q"] = pd.qcut(x.lean, 5, labels=False, duplicates="drop")
    out["h5_raw_lean_quintile"] = x.groupby("q").agg(n=("ex", "size"), ex_pct=("ex", lambda s: s.mean()*100),
                                                     fc_mean=("fc", "mean"))
    x = g[(g.h == 5) & (g.fc > 0)].copy()
    x["q"] = pd.qcut(x.fc, 3, labels=False, duplicates="drop")
    out["h5_pos_fc_tercile"] = x.groupby("q").agg(n=("ex", "size"), ex_pct=("ex", lambda s: s.mean()*100))
    s = d.book.sort_values(ascending=False)
    out["top_days_share"] = pd.Series(dict(top10_share=s.head(10).sum()/s.sum(), top30_share=s.head(30).sum()/s.sum(),
                                           total=s.sum()))
    return out
