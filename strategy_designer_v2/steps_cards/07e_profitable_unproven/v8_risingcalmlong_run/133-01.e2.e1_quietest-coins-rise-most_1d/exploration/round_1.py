import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]; days = data["days"]
    # coin mean daily return over all windows
    rows = []
    cm = {}
    for c in days:
        allr = pd.concat([d["coin_return"] for d in days[c].values()]).dropna()
        cm[c] = allr.mean()
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("day")
            dd["trend"] = last["regime_trend"].reindex(dd.index)
            dd["agit"] = last["regime_agitation"].reindex(dd.index)
            dd["alloc"] = last["postRebalance_current_allocation"].reindex(dd.index)
            dd["fc"] = last["forecast"].reindex(dd.index)
            dd["vol"] = last["volume"].reindex(dd.index)
            dd["ret"] = dd["close"].pct_change()
            dd["next_book"] = dd["book_return"].shift(-1)
            dd["next_coin"] = dd["coin_return"].shift(-1)
            # features
            up = (dd["ret"] > 0).astype(float)
            dd["upvol_share"] = (dd["vol"]*up).rolling(20).sum() / dd["vol"].rolling(20).sum()
            dd["r20"] = dd["close"]/dd["close"].shift(20)-1
            dd["sd20"] = dd["ret"].rolling(20).std()
            dd["fwd20"] = dd["close"].shift(-20)/dd["close"]-1
            dd["pos"] = np.arange(len(dd))
            dd["coin"] = c; dd["win"] = w; dd["year"] = dd.index.year
            rows.append(dd.reset_index())
    D = pd.concat(rows, ignore_index=True)
    D["cmean"] = D["coin"].map(cm)
    R = D[(D.trend == "rising") & (D.agit == "calm") & D.next_book.notna()].copy()
    R["mkt"] = R["alloc"] * R["cmean"]
    daily = R.groupby("day").agg(book=("next_book", "mean"), hold=("next_coin", "mean"), mkt=("mkt", "mean"))
    out["book overall (bps/day)"] = pd.Series({"book": daily.book.mean()*1e4, "hold": daily.hold.mean()*1e4,
        "market part": daily.mkt.mean()*1e4, "timing": (daily.book - daily.mkt).mean()*1e4,
        "t timing": stats.ttest_1samp(daily.book - daily.mkt, 0).statistic, "days": len(daily),
        "mean alloc": R.alloc.mean()})
    g = R.groupby("coin")
    out["by coin"] = pd.DataFrame({"days": g.size(), "sum book %": g.next_book.sum()*100,
        "sum mkt %": g.mkt.sum()*100, "mean alloc": g.alloc.mean(), "coin mean bps": g.cmean.first()*1e4,
        "hold sum %": g.next_coin.sum()*100})
    g = R.groupby("win")
    out["by window"] = pd.DataFrame({"days": g.size(), "sum book %": g.next_book.sum()*100, "hold sum %": g.next_coin.sum()*100})
    g = R.groupby("year")
    out["by year"] = pd.DataFrame({"days": g.size(), "sum book %": g.next_book.sum()*100, "hold sum %": g.next_coin.sum()*100, "mean alloc": g.alloc.mean()})
    # concentration: top days
    cs = R.next_book.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total sum %": cs.sum()*100, "top10 coin-days %": cs.head(10).sum()*100,
        "top30 %": cs.head(30).sum()*100, "n": len(cs)})
    # allocation size vs next-day excess
    R["ex1"] = R.next_coin - R.cmean
    R["aq"] = pd.qcut(R.alloc.rank(method="first"), 5, labels=False)
    out["alloc quintile vs next-day excess (bps)"] = R.groupby("aq").agg(alloc=("alloc", "mean"), ex=("ex1", lambda x: x.mean()*1e4), n=("ex1", "size"))
    # grid 20 in regime: features vs fwd20 excess
    G = D[(D.pos % 20 == 0) & (D.trend == "rising") & (D.agit == "calm") & D.fwd20.notna()].copy()
    m20 = {}
    for c in D.coin.unique():
        s = D[(D.coin == c) & (D.pos % 20 == 0)].fwd20.dropna(); m20[c] = s.mean()
    G["ex20"] = G.fwd20 - G.coin.map(m20)
    res = {}
    for f in ["upvol_share", "r20", "sd20", "fc"]:
        x = G[[f, "ex20"]].dropna()
        if len(x) > 10:
            lr = stats.linregress(x[f], x.ex20)
            res[f] = {"n": len(x), "slope t": lr.slope/lr.stderr, "corr": lr.rvalue}
    out["grid20 regime: feature vs excess20"] = pd.DataFrame(res).T
    out["grid20 mean ex20 %, t"] = pd.Series({"mean": G.ex20.mean()*100, "t": stats.ttest_1samp(G.ex20, 0).statistic, "n": len(G),
        "mean fwd20 %": G.fwd20.mean()*100})
    # daily-level: upvol share and r20 terciles vs next-day excess in regime
    for f in ["upvol_share", "r20", "sd20"]:
        x = R[[f, "ex1"]].dropna()
        x["q"] = pd.qcut(x[f], 3, labels=False)
        out[f"{f} tercile vs next-day excess bps"] = x.groupby("q").ex1.agg(lambda s: s.mean()*1e4)
    # regime day position in period: days since entering regime
    R2 = D.copy(); R2["inr"] = (R2.trend == "rising") & (R2.agit == "calm")
    R2["grp"] = (R2.inr != R2.groupby(["coin", "win"]).inr.shift()).cumsum()
    R2["age"] = R2.groupby("grp").cumcount()
    Ra = R2[R2.inr & R2.next_book.notna()].copy()
    Ra["agebin"] = pd.cut(Ra.age, [-1, 10, 30, 60, 1000])
    out["regime age vs book/hold bps"] = Ra.groupby("agebin").agg(n=("next_book", "size"), book=("next_book", lambda s: s.mean()*1e4), hold=("next_coin", lambda s: s.mean()*1e4))
    return out
