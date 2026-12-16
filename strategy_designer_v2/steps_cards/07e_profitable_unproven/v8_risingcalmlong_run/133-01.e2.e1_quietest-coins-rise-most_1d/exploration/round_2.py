import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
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
            dd["svol"] = last["sizing_realised_vol"].reindex(dd.index)
            dd["vol"] = last["volume"].reindex(dd.index)
            dd["ret"] = dd["close"].pct_change()
            dd["next_book"] = dd["book_return"].shift(-1)
            dd["next_coin"] = dd["coin_return"].shift(-1)
            up = (dd["ret"] > 0).astype(float)
            dd["upvol_share"] = (dd["vol"]*up).rolling(20).sum() / dd["vol"].rolling(20).sum()
            dd["upvol10"] = (dd["vol"]*up).rolling(10).sum() / dd["vol"].rolling(10).sum()
            dd["r20"] = dd["close"]/dd["close"].shift(20)-1
            dd["sd20"] = dd["ret"].rolling(20).std()
            dd["sd365"] = dd["ret"].rolling(365, min_periods=200).std()
            dd["qratio"] = dd["sd20"]/dd["sd365"]
            for h in (5, 10, 20):
                dd[f"fwd{h}"] = dd["close"].shift(-h)/dd["close"]-1
            dd["pos"] = np.arange(len(dd))
            inr = (dd.trend == "rising") & (dd.agit == "calm")
            grp = (inr != inr.shift()).cumsum()
            dd["age"] = inr.groupby(grp).cumcount()
            dd["inr"] = inr
            dd["coin"] = c; dd["win"] = w; dd["year"] = dd.index.year
            rows.append(dd.reset_index())
    D = pd.concat(rows, ignore_index=True)
    cm = D.groupby("coin").coin_return.mean()
    D["cmean"] = D.coin.map(cm)
    R = D[D.inr & D.next_book.notna()].copy()
    R["mkt"] = R.alloc * R.cmean
    R["timing"] = R.next_book - R.mkt
    g = R.groupby("coin")
    out["timing by coin (sum %, mean bps)"] = pd.DataFrame({"sum timing %": g.timing.sum()*100, "mean bps": g.timing.mean()*1e4, "mean svol": g.svol.mean()})
    g = R.groupby("year")
    out["timing by year"] = pd.DataFrame({"sum timing %": g.timing.sum()*100, "mean alloc": g.alloc.mean()})
    # regime age bins, non-overlapping per horizon
    res = {}
    for h in (5, 10, 20):
        m = {c: D[(D.coin == c) & (D.pos % h == 0)][f"fwd{h}"].dropna().mean() for c in D.coin.unique()}
        G = D[(D.pos % h == 0) & D.inr & D[f"fwd{h}"].notna()].copy()
        G["ex"] = G[f"fwd{h}"] - G.coin.map(m)
        G["ab"] = pd.cut(G.age, [-1, 10, 30, 60, 1000])
        for k, s in G.groupby("ab").ex:
            res[(h, str(k))] = {"n": len(s), "mean ex %": s.mean()*100, "t": stats.ttest_1samp(s, 0).statistic if len(s) > 2 else np.nan}
        for f in ["upvol_share", "upvol10", "r20", "sd20", "qratio", "age", "fc"]:
            x = G[[f, "ex"]].dropna()
            if len(x) > 10:
                lr = stats.linregress(x[f], x.ex)
                res[(h, "slope " + f)] = {"n": len(x), "mean ex %": lr.rvalue, "t": lr.slope/lr.stderr}
    out["grid by horizon: age bins and slopes (mean ex% or corr)"] = pd.DataFrame(res).T
    # age x coin for 10-30 window, daily
    R["ab"] = pd.cut(R.age, [-1, 10, 30, 60, 1000])
    out["age bin x coin hold excess bps (daily)"] = R.assign(ex=(R.next_coin-R.cmean)*1e4).pivot_table(index="coin", columns="ab", values="ex", aggfunc="mean")
    out["age bin x coin n"] = R.pivot_table(index="coin", columns="ab", values="ex1" if "ex1" in R else "next_coin", aggfunc="size")
    # periods counted: number of regime periods with age>=10
    out["regime periods reaching age 10, 30"] = pd.Series({"periods": int((R.age == 0).sum()), "reach10": int((R.age == 10).sum()), "reach30": int((R.age == 30).sum())})
    # daily: alloc vs svol and gain per unit alloc by coin
    out["corr alloc svol"] = float(R[["alloc", "svol"]].dropna().corr().iloc[0, 1])
    return out
