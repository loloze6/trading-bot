def explore(data):
    import pandas as pd, numpy as np
    out = {}
    # trades summary
    rows = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if t is None or len(t) == 0: continue
            tt = t.copy(); tt["coin"] = coin; tt["window"] = w
            rows.append(tt)
    T = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    if len(T):
        T["year"] = pd.to_datetime(T["entry_time"]).dt.year
        out["trades_by_coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count","mean","sum"])
        out["trades_by_window"] = T.groupby("window")["net_profit_loss_percent"].agg(["count","mean","sum"])
        out["trades_by_year"] = T.groupby("year")["net_profit_loss_percent"].agg(["count","mean","sum"])
        out["trade_dist"] = T["net_profit_loss_percent"].describe()
        out["trade_sides"] = T["side"].value_counts()
        out["duration_days"] = (T["duration_minutes"]/1440).describe()
    # bar-level: per entry features and path
    feats = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = pd.Series(c).pct_change()
            sd = r.rolling(20).std()
            alloc = b["postRebalance_current_allocation"].fillna(0).values
            prev = np.r_[0, alloc[:-1]]
            n = len(b)
            for i in range(n):
                if alloc[i] < 0 and prev[i] >= 0:
                    j = min(i+10, n-1)
                    path = c[i:j+1]/c[i]-1
                    fall = r.iloc[i-2]/sd.iloc[i-2] if i >= 22 else np.nan
                    slide = (c[i]/c[i-2]-1)/(sd.iloc[i]*np.sqrt(2)) if i >= 22 else np.nan
                    ret10b = c[i]/c[i-10]-1 if i>=10 else np.nan
                    ret30b = c[i]/c[i-30]-1 if i>=30 else np.nan
                    ret1 = r.iloc[i]
                    ma = pd.Series(c[:i+1]).tail(50).mean()
                    feats.append(dict(coin=coin, window=w, fwd10=c[j]/c[i]-1, maxup=path.max(), mindn=path.min(),
                                      fall=fall, slide=slide, ret10b=ret10b, ret30b=ret30b, ret1=ret1,
                                      dist50=c[i]/ma-1, alloc=alloc[i], sdv=sd.iloc[i], lastday=r.iloc[i]))
    F = pd.DataFrame(feats)
    out["n_entries"] = len(F)
    if len(F):
        F["short_ret"] = -F["fwd10"]
        out["entries_desc"] = F[["short_ret","maxup","mindn","fall","slide","ret10b","ret30b","lastday","dist50","alloc"]].describe().T
        for col in ["fall","slide","ret10b","ret30b","lastday","dist50","sdv"]:
            q = pd.qcut(F[col].rank(method="first"), 3, labels=["lo","mid","hi"])
            out["by_"+col] = F.groupby(q)["short_ret"].agg(["count","mean","median"])
        out["corr"] = F[["short_ret","fall","slide","ret10b","ret30b","lastday","dist50","sdv"]].corr()["short_ret"]
        out["losers_share_maxup_gt5pct"] = float((F["maxup"]>0.05).mean())
    # book daily on regime days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = (b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            bd = pd.DataFrame({"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),"reg":reg.values})
            bd = bd.groupby("day")["reg"].last()
            dd = d.copy(); dd["day"]=pd.to_datetime(dd["day"]).dt.floor("D")
            dd["regprev"] = dd["day"].map(bd).shift(1)
            dd["coin"]=coin; dd["window"]=w
            D.append(dd)
    D = pd.concat(D)
    Dr = D[D["regprev"]==True].dropna(subset=["book_return"])
    out["book_by_window"] = Dr.groupby("window")["book_return"].agg(["count","mean","sum"])
    out["book_by_coin"] = Dr.groupby("coin")["book_return"].agg(["count","mean","sum"])
    return out
