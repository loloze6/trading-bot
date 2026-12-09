def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # daily coin-level frame
    rows = []
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.set_index("day")
            dd["alloc"] = last["postRebalance_current_allocation"].reindex(dd.index)
            dd["trend"] = last["regime_trend"].reindex(dd.index)
            dd["agit"] = last["regime_agitation"].reindex(dd.index)
            dd["fc"] = last["forecast"].reindex(dd.index)
            dd["alloc_prev"] = dd["alloc"].shift(1)
            dd["trend_prev"] = dd["trend"].shift(1); dd["agit_prev"] = dd["agit"].shift(1)
            # 28d return and efficiency at close
            cl = dd["close"]
            r1 = cl.pct_change()
            dd["ret28"] = cl / cl.shift(28) - 1
            dd["er28"] = (cl - cl.shift(28)).abs() / cl.diff().abs().rolling(28).sum()
            for h in (5, 7, 14, 28):
                dd[f"fwd{h}"] = cl.shift(-h) / cl - 1
            dd["pos"] = np.arange(len(dd))
            dd["coin"] = c; dd["win"] = w
            rows.append(dd.reset_index())
    df = pd.concat(rows, ignore_index=True)
    df["year"] = df["day"].dt.year
    mu = df.groupby("coin")["coin_return"].mean()
    df["mu"] = df["coin"].map(mu)
    df["drift_part"] = df["alloc_prev"] * df["mu"]
    df["contrib"] = df["alloc_prev"] * df["coin_return"]
    book = df.groupby("day").agg(book=("book_return", "mean"), hold=("coin_return", "mean"),
                                 drift=("drift_part", "mean"), contrib=("contrib", "mean"))
    def sh(x): x = x.dropna(); return x.mean() / x.std() * np.sqrt(365)
    out["book summary"] = pd.Series({"book mean bps": book.book.mean()*1e4, "drift part bps": book.drift.mean()*1e4,
        "timing part bps": (book.book.mean()-book.drift.mean())*1e4, "book sharpe": sh(book.book),
        "hold sharpe": sh(book.hold), "days": book.book.notna().sum()})
    # per coin contribution (sum of contrib / n coins that day)
    ncoin = df.groupby("day")["coin"].transform("count")
    df["w_contrib"] = df["contrib"] / ncoin
    df["w_drift"] = df["drift_part"] / ncoin
    tot = df["w_contrib"].sum()
    pc = df.groupby("coin").agg(share=("w_contrib", lambda x: x.sum()/tot), drift_share=("w_drift", lambda x: x.sum()/tot),
                                days=("w_contrib", "size"), mean_alloc=("alloc_prev", "mean"))
    out["by coin"] = pc.round(3)
    out["by window"] = df.groupby("win").agg(share=("w_contrib", lambda x: x.sum()/tot),
                                             drift_share=("w_drift", lambda x: x.sum()/tot)).round(3)
    out["by year"] = df.groupby("year").agg(share=("w_contrib", lambda x: x.sum()/tot),
                                            hold_mean_bps=("coin_return", lambda x: x.mean()*1e4)).round(3)
    df["reg"] = df["trend_prev"].astype(str) + " " + df["agit_prev"].astype(str)
    inpos = df[df["alloc_prev"].abs() > 1e-6]
    out["by regime"] = df.groupby("reg").agg(share=("w_contrib", lambda x: x.sum()/tot),
        drift_share=("w_drift", lambda x: x.sum()/tot), coin_days=("w_contrib", "size"),
        inpos_days=("alloc_prev", lambda x: (x.abs() > 1e-6).sum())).round(3)
    out["in-position mean coin return by regime bps"] = inpos.groupby("reg")["coin_return"].agg(["mean", "count"]).assign(mean=lambda t: t["mean"]*1e4).round(2)
    # top trades share
    tr = []
    for c in data["trades"]:
        for w, t in data["trades"][c].items():
            if len(t): tr.append(t.assign(coin=c))
    tr = pd.concat(tr)
    p = tr["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5 sum": p.head(5).sum(), "top10 sum": p.head(10).sum(),
                               "median": p.median(), "win share": (p > 0).mean()})
    # horizon test on grid, forecast>0 vs excess
    res = []
    for h in (5, 7, 14, 28):
        g = df[df["pos"] % h == 0].dropna(subset=[f"fwd{h}", "fc"]).copy()
        m = g.groupby("coin")[f"fwd{h}"].transform("mean")
        g["ex"] = g[f"fwd{h}"] - m
        a = g[g["fc"] > 0]
        b = g[g["fc"] <= 0]
        sl = stats.linregress(g["fc"], g["ex"])
        res.append({"h": h, "slope t": sl.slope/sl.stderr, "n": len(g), "ex fc>0 %": a["ex"].mean()*100,
                    "ex fc=0 %": b["ex"].mean()*100, "welch t": stats.ttest_ind(a["ex"], b["ex"], equal_var=False).statistic,
                    "raw fc>0 %": a[f"fwd{h}"].mean()*100, "raw fc=0 %": b[f"fwd{h}"].mean()*100})
    out["horizons"] = pd.DataFrame(res).round(3)
    # components on 14-grid: ret28 vs er28 among rising
    g = df[df["pos"] % 14 == 0].dropna(subset=["fwd14", "ret28", "er28"]).copy()
    g["ex"] = g["fwd14"] - g.groupby("coin")["fwd14"].transform("mean")
    up = g[g["ret28"] > 0].copy()
    X = np.column_stack([np.ones(len(up)), stats.zscore(up["ret28"]), stats.zscore(up["er28"])])
    beta, *_ = np.linalg.lstsq(X, up["ex"].values, rcond=None)
    resid = up["ex"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    out["rising: ex on z(ret28), z(er28)"] = pd.Series({"b ret28": beta[1], "t ret28": beta[1]/np.sqrt(cov[1,1]),
        "b er28": beta[2], "t er28": beta[2]/np.sqrt(cov[2,2]), "n": len(up)})
    up["q_ret"] = pd.qcut(up["ret28"], 3, labels=["lo", "mid", "hi"])
    up["q_er"] = pd.qcut(up["er28"], 3, labels=["jumpy", "mid", "smooth"])
    out["rising: mean ex14 % by ret tercile x er tercile"] = (up.pivot_table(index="q_ret", columns="q_er", values="ex", aggfunc="mean")*100).round(2)
    dn = g[g["ret28"] <= 0].copy()
    dn["q_er"] = pd.qcut(dn["er28"], 3, labels=["jumpy", "mid", "smooth"])
    out["falling: mean ex14 % by er tercile"] = dn.groupby("q_er")["ex"].agg(["mean", "count"]).assign(mean=lambda t: t["mean"]*100).round(2)
    g["reg"] = g["trend"].astype(str) + " " + g["agit"].astype(str)
    a = g[g["ret28"] > 0]
    out["rising-28d cases ex14 by regime"] = a.groupby("reg")["ex"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))]).round(3)
    return out
