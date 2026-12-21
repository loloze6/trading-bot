def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # ---- book daily returns, decomposition
    rows = []
    for c in days:
        allr = pd.concat([days[c][w]["coin_return"] for w in days[c]]).dropna()
        mu = allr.mean()
        for w in days[c]:
            d = days[c][w].copy()
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            al = b.groupby("day")["postRebalance_current_allocation"].last()
            rg = b.groupby("day")[["regime_trend","regime_agitation"]].last()
            d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            d = d.set_index("day")
            d["pos"] = al.reindex(d.index).shift(1)
            d["trend"] = rg["regime_trend"].reindex(d.index).shift(1)
            d["agit"] = rg["regime_agitation"].reindex(d.index).shift(1)
            d["mkt"] = d["pos"] * mu
            d["coin"] = c; d["w"] = w
            rows.append(d.reset_index())
    D = pd.concat(rows).dropna(subset=["book_return"])
    D["year"] = pd.to_datetime(D["day"]).dt.year
    byday = D.groupby("day").agg(book=("book_return","mean"), mkt=("mkt","mean"), hold=("coin_return","mean"))
    out["book_decomp"] = pd.Series({"mean_book_bps": byday.book.mean()*1e4, "mkt_rise_bps": byday.mkt.mean()*1e4,
        "timing_bps": (byday.book-byday.mkt).mean()*1e4, "hold_bps": byday.hold.mean()*1e4,
        "sharpe_book": byday.book.mean()/byday.book.std()*np.sqrt(365),
        "sharpe_hold": byday.hold.mean()/byday.hold.std()*np.sqrt(365), "ndays": len(byday)})
    nd = byday.shape[0]
    D["contrib"] = D["book_return"]  # per coin-day
    cc = D.groupby("coin").agg(sum_ret=("book_return","sum"), mean_bps=("book_return",lambda x: x.mean()*1e4),
        mkt_bps=("mkt",lambda x: x.mean()*1e4), n=("book_return","size"), inpos=("pos",lambda x:(x.abs()>1e-6).mean()))
    out["by_coin"] = cc
    yy = D.groupby("year").agg(sum_ret=("book_return","sum"), mean_bps=("book_return",lambda x: x.mean()*1e4),
        hold_bps=("coin_return",lambda x: x.mean()*1e4), mkt_bps=("mkt",lambda x: x.mean()*1e4), n=("book_return","size"))
    out["by_year"] = yy
    out["by_window"] = D.groupby("w").agg(mean_bps=("book_return",lambda x: x.mean()*1e4), hold_bps=("coin_return",lambda x: x.mean()*1e4), n=("book_return","size"))
    P = D[D["pos"].abs()>1e-6]
    out["by_regime_inpos"] = P.groupby(["trend","agit"]).agg(n=("book_return","size"), mean_bps=("book_return",lambda x: x.mean()*1e4),
        sum_ret=("book_return","sum"), coin_bps=("coin_return",lambda x: x.mean()*1e4))
    out["by_regime_all"] = D.groupby(["trend","agit"]).agg(n=("book_return","size"), coin_bps=("coin_return",lambda x: x.mean()*1e4), inpos=("pos",lambda x:(x.abs()>1e-6).mean()))
    # top days concentration
    s = D["book_return"].sort_values(ascending=False)
    out["concentration"] = pd.Series({"total_sum": s.sum(), "top20_sum": s.head(20).sum(), "top50_sum": s.head(50).sum(), "bottom20_sum": s.tail(20).sum()})
    # ---- case analysis at various horizons
    res = []
    for h in [1,2,3,5,10,20]:
        cases = []
        for c in bars:
            allg = []
            for w in bars[c]:
                b = bars[c][w].reset_index(drop=True)
                cl = b["close"].values
                idx = np.arange(0, len(b)-h, h)
                fr = cl[idx+h]/cl[idx]-1
                allg.append(fr)
                f = b["forecast"].values[idx]
                tr = b["regime_trend"].values[idx]
                ag = b["regime_agitation"].values[idx]
                dd = pd.to_datetime(b["timestamp"]).dt.floor("D").values[idx]
                cases.append(pd.DataFrame({"coin":c,"f":f,"fr":fr,"day":dd,"tr":tr,"ag":ag}))
            mu = np.concatenate(allg).mean() if allg else np.nan
            for x in cases[-len(bars[c]):]:
                x["ex"] = x["fr"]-mu
        C = pd.concat(cases)
        K = C[C.f>0]
        g = K.groupby("day")["ex"].sum(); n=len(K); dN=len(g)
        m = K.ex.mean()
        se = np.sqrt((g**2).sum()*dN/(dN-1))/n
        q = pd.qcut(K.f.rank(method="first"),3,labels=False)
        nonc = C[C.f<=0]
        res.append({"h":h,"cases":n,"days":dN,"mean_ex_%":m*100,"t":m/se,"total_%":K.fr.mean()*100,
                    "top_minus_bot_%":(K.ex[q==2].mean()-K.ex[q==0].mean())*100,
                    "noncase_ex_%":nonc.ex.mean()*100})
        if h==5:
            out["h5_by_regime"] = K.groupby(["tr","ag"]).agg(n=("ex","size"), ex_pct=("ex",lambda x:x.mean()*100), t=("ex",lambda x: x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
            out["h5_by_coin"] = K.groupby("coin").agg(n=("ex","size"), ex_pct=("ex",lambda x:x.mean()*100))
            out["h5_flat_by_regime"] = nonc.groupby(["tr","ag"]).agg(n=("ex","size"), ex_pct=("ex",lambda x:x.mean()*100))
    out["horizons"] = pd.DataFrame(res)
    return out
