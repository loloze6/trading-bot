import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1)/b["close"] - 1
            b["bk1"] = b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["rc"] = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            for h in [1,3,5,10,20]:
                b[f"f{h}"] = b["close"].shift(-h)/b["close"] - 1
            b["idx"] = np.arange(len(b))
            b["coin"] = c; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fc"] = b["forecast"]
            # past features
            b["r20"] = b["close"]/b["close"].shift(20) - 1
            up = (b["close"].diff() > 0).astype(float)
            b["upshare20"] = up.rolling(20).mean()
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {h: B.groupby("coin")[f"f{h}"].apply(lambda s: s.mean()) for h in [1,3,5,10,20]}
    R = B[B["rc"] & B["bk1"].notna()].copy()
    R["gain"] = R["pos"]*R["ret1"]
    R["mkt"] = R["pos"]*R["coin"].map(drift[1])
    # daily book (mean over coins in regime that day)
    R["day"] = pd.to_datetime(R["timestamp"]).dt.floor("D")
    D = R.groupby("day").agg(book=("bk1","mean"), hold=("ret1","mean"), mkt=("mkt","mean"), gain=("gain","mean"))
    out["book summary"] = pd.Series({
        "days": len(D), "book mean bps": D.book.mean()*1e4, "book t": stats.ttest_1samp(D.book,0)[1] and D.book.mean()/D.book.std()*np.sqrt(len(D)),
        "hold mean bps": D.hold.mean()*1e4, "market-rise part bps": D.mkt.mean()*1e4,
        "timing part bps": (D.book.mean()-D.mkt.mean())*1e4,
        "sharpe book": D.book.mean()/D.book.std()*np.sqrt(365), "sharpe hold": D.hold.mean()/D.hold.std()*np.sqrt(365),
        "top10 days share of sum": D.book.nlargest(10).sum()/D.book.sum(),
        "mean pos": R.pos.mean()})
    out["by coin"] = R.groupby("coin").agg(n=("bk1","size"), bk_bps=("bk1", lambda s: s.mean()*1e4), sumbk=("bk1","sum"), hold_bps=("ret1", lambda s: s.mean()*1e4), pos=("pos","mean"))
    out["by window"] = R.groupby("win").agg(n=("bk1","size"), sumbk=("bk1","sum"), hold_sum=("ret1","sum"), pos=("pos","mean"))
    out["by year"] = R.groupby("year").agg(n=("bk1","size"), sumbk=("bk1","sum"), hold_sum=("ret1","sum"))
    # forecast vs forward excess by horizon, non-overlapping grid, in regime
    res = []
    for h in [1,3,5,10,20]:
        G = B[(B["idx"] % h == 0) & B["rc"] & B[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift[h])
        G["q"] = pd.cut(G["fc"], [-1, 0, 5, 10, 21], labels=["0","0-5","5-10","10+"])
        on = G[G.fc>0]; off = G[G.fc<=0]
        slope = stats.linregress(G.fc, G.ex)
        tw = stats.ttest_ind(on.ex, off.ex, equal_var=False)
        res.append({"h":h,"n":len(G),"n_on":len(on),"ex_on%":on.ex.mean()*100,"ex_off%":off.ex.mean()*100,"welch t":tw.statistic,"slope t":slope.slope/slope.stderr})
        out[f"buckets h{h}"] = G.groupby("q", observed=True)["ex"].agg(["size","mean"]).assign(mean=lambda d: d["mean"]*100)
    out["horizons"] = pd.DataFrame(res)
    # up share (brief's own) vs fwd 10 controlling r20, in regime grid
    G = B[(B["idx"]%10==0)&B["rc"]&B["f10"].notna()&B["upshare20"].notna()].copy()
    G["ex"] = G["f10"]-G["coin"].map(drift[10])
    G["us_q"] = pd.qcut(G["upshare20"], 3, labels=False, duplicates="drop")
    G["r20_q"] = pd.qcut(G["r20"], 3, labels=False, duplicates="drop")
    out["upshare x r20 ex10 %"] = G.pivot_table(index="us_q", columns="r20_q", values="ex", aggfunc="mean")*100
    out["upshare x r20 n"] = G.pivot_table(index="us_q", columns="r20_q", values="ex", aggfunc="size")
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for w, t in ws.items() if len(t)], ignore_index=True)
    out["trades"] = pd.Series({"n": len(T), "mean net %": T.net_profit_loss_percent.mean(), "median": T.net_profit_loss_percent.median(),
        "win share": (T.net_profit_loss_percent>0).mean(), "top5 share of sum": T.net_profit_loss_percent.nlargest(5).sum()/T.net_profit_loss_percent.sum()})
    return out
