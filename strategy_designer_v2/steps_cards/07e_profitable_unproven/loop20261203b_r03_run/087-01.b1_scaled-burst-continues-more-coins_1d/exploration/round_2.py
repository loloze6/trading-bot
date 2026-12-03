def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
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
    cm = D.groupby("coin")["coin_return"].mean()
    R2 = R.copy(); R2["mkt"] = R2["pos_prev"].fillna(0) * R2["coin"].map(cm)
    R2["timing"] = R2["book_return"] - R2["mkt"]
    out["book mean bps, market part bps, timing bps"] = f"{R2.book_return.mean()*1e4:.2f}, {R2.mkt.mean()*1e4:.2f}, {R2.timing.mean()*1e4:.2f}; book t {R2.book_return.mean()/R2.book_return.std()*np.sqrt(len(R2)):.2f}"
    s = R["book_return"].sort_values(ascending=False)
    out["share of total from top 5/10/20 coin-days"] = f"{s.head(5).sum()/s.sum():.2f}, {s.head(10).sum()/s.sum():.2f}, {s.head(20).sum()/s.sum():.2f}; total {s.sum():.3f}; n {len(s)}"
    # held vs flat days: coin return
    Rp = R[R.pos_prev.fillna(0) > 0]; Rf = R[R.pos_prev.fillna(0) <= 0]
    out["coin ret bps held days vs flat days (regime)"] = f"held {Rp.coin_return.mean()*1e4:.2f} n {len(Rp)}; flat {Rf.coin_return.mean()*1e4:.2f} n {len(Rf)}; welch t {stats.ttest_ind(Rp.coin_return, Rf.coin_return, equal_var=False)[0]:.2f}"
    T = []
    for c, wd in data["trades"].items():
        for w, t in wd.items():
            t = t.copy(); t["coin"] = c; t["win"] = w; T.append(t)
    T = pd.concat(T)
    T["dur_d"] = T["duration_minutes"] / 1440
    nt = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = f"n {len(T)}, mean net {nt.mean():.3f}%, median {nt.median():.3f}%, win share {(nt>0).mean():.2f}, top5 share of sum {nt.head(5).sum()/nt.sum():.2f}, mean dur days {T.dur_d.mean():.1f}"
    try:
        T["fbin"] = pd.qcut(T["entry_forecast"].rank(method="first"), 3, labels=False)
        out["trades by entry forecast tercile"] = T.groupby("fbin").agg(n=("net_profit_loss_percent", "size"), fc=("entry_forecast", "mean"), mean=("net_profit_loss_percent", "mean"), dur=("dur_d", "mean"))
    except Exception as e:
        out["trades fc err"] = str(e)
    T["dbin"] = pd.cut(T["dur_d"], [0, 3.5, 6.5, 12, 1000])
    out["trades by duration"] = T.groupby("dbin", observed=False).agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), sum=("net_profit_loss_percent", "sum"))
    out["trades by coin"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), sum=("net_profit_loss_percent", "sum"))
    recs = []
    for c, wd in data["bars"].items():
        for w, b in wd.items():
            cl = pd.Series(b["close"].values)
            r = cl.pct_change()
            sd = r.rolling(30).std()
            sc = (cl / cl.shift(3) - 1) / (sd * np.sqrt(3))
            r10 = cl / cl.shift(10) - 1
            r20 = cl / cl.shift(20) - 1
            hi20 = cl / cl.rolling(20).max() - 1
            inreg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            fcv = b["forecast"].values
            for h in [1, 3, 5, 10]:
                fwd = cl.shift(-h) / cl - 1
                for i in range(0, len(cl), h):
                    if inreg[i] and not np.isnan(fwd.iloc[i]) and not np.isnan(sc.iloc[i]):
                        recs.append((c, w, h, sc.iloc[i], r10.iloc[i], r20.iloc[i], hi20.iloc[i], fwd.iloc[i], fcv[i]))
    F = pd.DataFrame(recs, columns=["coin", "win", "h", "sc", "r10", "r20", "hi20", "fwd", "fc"])
    def tab(var, hs):
        res = []
        for h in hs:
            f = F[F.h == h].dropna(subset=[var]).copy()
            f["q"] = pd.qcut(f[var].rank(method="first"), 5, labels=False)
            g = f.groupby("q")["fwd"].mean()
            rho = stats.spearmanr(f[var], f.fwd)
            row = {f"q{int(k)}": v*100 for k, v in g.items()}
            row.update({"all": f.fwd.mean()*100, "n": len(f), "rho": rho[0], "p": rho[1]})
            res.append(pd.Series(row, name=f"h{h}"))
        return pd.DataFrame(res)
    out["fwd % by scaled 3d quintile"] = tab("sc", [1, 3, 5, 10])
    out["fwd % by 10d ret quintile"] = tab("r10", [3, 5, 10])
    out["fwd % by 20d ret quintile"] = tab("r20", [3, 5, 10])
    out["fwd % by dist from 20d high quintile"] = tab("hi20", [3, 5, 10])
    res = []
    for h in [1, 3, 5, 10]:
        f = F[F.h == h]
        a = f[f.fc > 0].fwd; z = f[f.fc <= 0].fwd
        res.append(pd.Series({"fc>0 mean%": a.mean()*100, "n>0": len(a), "fc=0 mean%": z.mean()*100, "n0": len(z), "welch t": stats.ttest_ind(a, z, equal_var=False)[0]}, name=f"h{h}"))
    out["fwd by forecast on/off"] = pd.DataFrame(res)
    out["fwd h5 by coin, fc>0 vs 0"] = F[F.h == 5].assign(on=lambda x: x.fc > 0).groupby(["coin", "on"])["fwd"].agg(["mean", "size"])
    return out
