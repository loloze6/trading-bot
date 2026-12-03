def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # per coin/window book contribution on regime days
    rows = []
    daylist = []
    for c, wd in data["days"].items():
        for w, d in wd.items():
            b = data["bars"][c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy()
            dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("day")
            dd["inreg_prev"] = ((last["regime_trend"] == "rising") & (last["regime_agitation"] == "agitated")).reindex(dd.index).shift(1)
            dd["pos_prev"] = last["postRebalance_current_allocation"].reindex(dd.index).shift(1)
            dd["coin"] = c; dd["win"] = w
            dd["year"] = dd.index.year
            daylist.append(dd.reset_index())
    D = pd.concat(daylist)
    R = D[D["inreg_prev"] == True].dropna(subset=["book_return", "coin_return"])
    out["regime coin-days by coin"] = R.groupby("coin").agg(n=("book_return", "size"), book_mean_bps=("book_return", lambda x: x.mean()*1e4), book_sum=("book_return", "sum"), coin_mean_bps=("coin_return", lambda x: x.mean()*1e4), pos_mean=("pos_prev", "mean"))
    out["regime by window"] = R.groupby("win").agg(n=("book_return", "size"), book_sum=("book_return", "sum"), coin_mean_bps=("coin_return", lambda x: x.mean()*1e4), pos_mean=("pos_prev", "mean"))
    out["regime by year"] = R.groupby("year").agg(n=("book_return", "size"), book_sum=("book_return", "sum"), coin_mean_bps=("coin_return", lambda x: x.mean()*1e4))
    # market rise part: pos x coin mean daily return (all windows)
    cm = D.groupby("coin")["coin_return"].mean()
    R2 = R.copy(); R2["mkt"] = R2["pos_prev"].fillna(0) * R2["coin"].map(cm)
    R2["timing"] = R2["book_return"] - R2["mkt"]
    out["book mean bps, market part bps, timing bps"] = f"{R2.book_return.mean()*1e4:.2f}, {R2.mkt.mean()*1e4:.2f}, {R2.timing.mean()*1e4:.2f}"
    # concentration: top days
    s = R["book_return"].sort_values(ascending=False)
    out["share of total from top 5/10/20 coin-days"] = f"{s.head(5).sum()/s.sum():.2f}, {s.head(10).sum()/s.sum():.2f}, {s.head(20).sum()/s.sum():.2f}; total {s.sum():.3f}; n {len(s)}"
    # trades
    T = []
    for c, wd in data["trades"].items():
        for w, t in wd.items():
            t = t.copy(); t["coin"] = c; t["win"] = w; T.append(t)
    T = pd.concat(T)
    T["dur_d"] = T["duration_minutes"] / 1440
    nt = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = f"n {len(T)}, mean net {nt.mean():.3f}%, median {nt.median():.3f}%, win share {(nt>0).mean():.2f}, top5 share of sum {nt.head(5).sum()/nt.sum():.2f}, mean dur days {T.dur_d.mean():.1f}"
    T["fbin"] = pd.qcut(T["entry_forecast"], 3, labels=["lo", "mid", "hi"], duplicates="drop")
    out["trades by entry forecast tercile"] = T.groupby("fbin").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), dur=("dur_d", "mean"))
    T["dbin"] = pd.cut(T["dur_d"], [0, 3.5, 6.5, 12, 1000])
    out["trades by duration"] = T.groupby("dbin").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), sum=("net_profit_loss_percent", "sum"))
    # forward returns from regime bars on grid, by scaled 3d return quintile, horizons 1,3,5,10
    recs = []
    for c, wd in data["bars"].items():
        for w, b in wd.items():
            cl = b["close"].values
            r = pd.Series(cl).pct_change()
            sd = r.rolling(30).std()
            sc = (pd.Series(cl) / pd.Series(cl).shift(3) - 1) / (sd * np.sqrt(3))
            r10 = pd.Series(cl) / pd.Series(cl).shift(10) - 1
            inreg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            for h in [1, 3, 5, 10]:
                fwd = pd.Series(cl).shift(-h) / pd.Series(cl) - 1
                for i in range(0, len(cl), h):
                    if inreg[i] and not np.isnan(fwd.iloc[i]) and not np.isnan(sc.iloc[i]):
                        recs.append((c, w, h, sc.iloc[i], r10.iloc[i], fwd.iloc[i], b["forecast"].iloc[i]))
    F = pd.DataFrame(recs, columns=["coin", "win", "h", "sc", "r10", "fwd", "fc"])
    allm = {}
    res = []
    for h in [1, 3, 5, 10]:
        f = F[F.h == h].copy()
        f["q"] = pd.qcut(f["sc"], 5, labels=False)
        g = f.groupby("q")["fwd"].agg(["mean", "size"])
        rho = stats.spearmanr(f.sc, f.fwd)
        res.append(pd.Series({**{f"q{int(k)}": v*100 for k, v in g["mean"].items()}, "all": f.fwd.mean()*100, "n": len(f), "rho": rho[0], "p": rho[1], "fc>0 mean": f[f.fc > 0].fwd.mean()*100, "fc=0 mean": f[f.fc <= 0].fwd.mean()*100}, name=f"h{h}"))
    out["regime grid fwd % by scaled 3d quintile"] = pd.DataFrame(res)
    res = []
    for h in [3, 5, 10]:
        f = F[F.h == h].dropna(subset=["r10"]).copy()
        f["q"] = pd.qcut(f["r10"], 5, labels=False)
        g = f.groupby("q")["fwd"].mean()
        res.append(pd.Series({**{f"q{int(k)}": v*100 for k, v in g.items()}, "rho": stats.spearmanr(f.r10, f.fwd)[0]}, name=f"h{h}"))
    out["regime grid fwd % by 10d return quintile"] = pd.DataFrame(res)
    return out
