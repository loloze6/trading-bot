def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True)
            b["day"] = b["ts"].dt.floor("D")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["cret"] = b["close"].pct_change().shift(-1)
            b["mv20"] = b["close"]/b["close"].shift(20)-1
            b["coin"] = coin; b["w"] = w
            rows.append(b[["coin","w","day","pos","cret","regime_trend","regime_agitation","forecast","mv20"]])
    B = pd.concat(rows).dropna(subset=["cret"])
    def book(pos):
        x = B.assign(pnl=pos*B.cret)
        D = x.groupby(["w","day"]).agg(r=("pnl","mean"), h=("cret","mean")).reset_index().sort_values(["w","day"])
        sh = D.r.mean()/D.r.std()*np.sqrt(365); hs = D.h.mean()/D.h.std()*np.sqrt(365)
        eq = (1+D.r).cumprod(); dd = (eq/eq.cummax()-1).min()
        yr = eq.iloc[-1]**(365/len(D))-1
        lo = min(((D[D.w!=w].r.mean()/D[D.w!=w].r.std())*np.sqrt(365)) for w in D.w.unique())
        return pd.Series(dict(sharpe=sh, minus_hold=sh-hs, yearly=yr, maxdd=dd, calmar=yr/abs(dd), lowest_loo=lo))
    pos = B.pos
    longonly = pos.clip(lower=0)
    shortonly = pos.clip(upper=0)
    long_rising = longonly.where(B.regime_trend=="rising", 0)
    long_notfalling = longonly.where(B.regime_trend!="falling", 0)
    long_up20 = longonly.where(B.mv20>0, 0)
    out["books"] = pd.DataFrame({"all":book(pos),"long_only":book(longonly),"short_only":book(shortonly),
                                 "long_rising":book(long_rising),"long_not_falling":book(long_notfalling),
                                 "long_mv20_up":book(long_up20)}).T
    # condition-alone check on 10-bar grid
    cases = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True); c = b.close.values
            mv20 = b.close/b.close.shift(20)-1
            for t in range(0, len(b)-10, 10):
                cases.append(dict(coin=coin, r=c[t+10]/c[t]-1, f=b.forecast.iloc[t],
                                  trend=b.regime_trend.iloc[t], up20=mv20.iloc[t]>0))
    C = pd.DataFrame(cases)
    C["r_ex"] = C.r - C.coin.map(C.groupby("coin").r.mean())
    C["grp"] = np.where(C.f>0,"long_sig",np.where(C.f<0,"short_sig","nosig"))
    def agg(x): return pd.Series(dict(n=len(x), mean_ex=x.r_ex.mean(), t=x.r_ex.mean()/(x.r_ex.std()/np.sqrt(len(x)))))
    out["ex_by_trend_grp"] = C.groupby(["trend","grp"]).apply(agg)
    out["ex_by_up20_grp"] = C.groupby(["up20","grp"]).apply(agg)
    # long-signal cases graded by forecast within long side
    L = C[C.f>0].copy(); L["fq"] = pd.qcut(L.f, 2, labels=["lo","hi"])
    out["long_by_fq"] = L.groupby("fq").apply(agg)
    return out
