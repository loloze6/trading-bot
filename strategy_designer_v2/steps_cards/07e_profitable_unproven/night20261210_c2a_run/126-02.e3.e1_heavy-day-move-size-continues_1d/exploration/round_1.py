def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # ---- book by coin / window / year on regime days
    rows = []
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            reg = b.groupby("day").last()[["regime_trend","regime_agitation","postRebalance_current_allocation"]]
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("day").join(reg)
            dd["prev_reg"] = ((dd["regime_trend"]=="rising")&(dd["regime_agitation"]=="calm")).shift(1)
            dd["prev_pos"] = dd["postRebalance_current_allocation"].shift(1)
            dd["coin"]=c; dd["window"]=w; dd["year"]=dd.index.year
            rows.append(dd.reset_index())
    D = pd.concat(rows)
    D = D[D["prev_reg"]==True].dropna(subset=["book_return","coin_return"])
    cm = D["coin_return"].groupby(D["coin"]).transform("mean")
    D["drift_part"] = D["prev_pos"].fillna(0)*cm
    D["inpos"] = D["prev_pos"].fillna(0).abs()>1e-6
    g = D.groupby("coin").agg(days=("book_return","size"), inpos=("inpos","sum"),
        book_sum=("book_return","sum"), drift_sum=("drift_part","sum"), coin_mean=("coin_return","mean"))
    out["by_coin"] = g
    out["by_window"] = D.groupby("window").agg(days=("book_return","size"), inpos=("inpos","sum"), book_sum=("book_return","sum"), hold_sum=("coin_return","sum"))
    out["by_year"] = D.groupby("year").agg(days=("book_return","size"), inpos=("inpos","sum"), book_sum=("book_return","sum"), hold_sum=("coin_return","sum"))
    out["drift_share_of_book"] = float(D["drift_part"].sum()/D["book_return"].sum())
    # top day concentration
    pos = D[D["inpos"]]["book_return"].sort_values(ascending=False)
    out["book_total_sum"] = float(D["book_return"].sum())
    out["top10_days_sum"] = float(pos.head(10).sum())
    # ---- event study on rising calm bars
    ev = []; drift = {}
    for c in bars:
        allr = {h: [] for h in (1,3,5,10)}
        for w, b in bars[c].items():
            cl = b["close"].values
            for h in allr:
                idx = np.arange(0, len(cl)-h, h)
                allr[h] += list(cl[idx+h]/cl[idx]-1)
        drift[c] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"]; r = cl.pct_change()
            vr = b["volume"]/b["volume"].shift(1).rolling(30, min_periods=20).mean()
            sd = r.rolling(30, min_periods=20).std()
            sc = r/sd
            rc = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            for h in (1,3,5,10):
                b[f"f{h}"] = cl.shift(-h)/cl-1 - drift[c][h]
            e = pd.DataFrame({"coin":c,"window":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "vr":vr,"sc":sc,"r":r,"rc":rc,"pos":(b["postRebalance_current_allocation"].abs()>1e-6),
                **{f"f{h}":b[f"f{h}"] for h in (1,3,5,10)}})
            ev.append(e)
    E = pd.concat(ev)
    E = E[E["rc"] & (E["r"]>0)].dropna(subset=["vr","sc"])
    E["vbin"] = pd.cut(E["vr"], [0,0.8,1.2,2,3,100])
    E["sbin"] = pd.qcut(E["sc"], 4, labels=False)
    def summ(G):
        res = {}
        for h in (1,3,5,10):
            x = G[f"f{h}"].dropna()
            res[f"m{h}"] = x.mean(); res[f"t{h}"] = stats.ttest_1samp(x,0).statistic if len(x)>2 else np.nan
        res["n"] = len(G)
        return pd.Series(res)
    out["up_days_by_volratio"] = E.groupby("vbin").apply(summ)
    H = E[E["vr"]>=2]
    out["heavy_by_scaled_quartile_allup"] = E.groupby("sbin").apply(summ)
    H = H.copy(); H["sbin2"] = pd.qcut(H["sc"], 3, labels=False)
    out["heavy_by_scaled_tercile"] = H.groupby("sbin2").apply(summ)
    out["heavy_by_coin"] = H.groupby("coin").apply(summ)[["n","m5","t5"]]
    # all rising calm days, by down/up
    return out
