def explore(data):
    import numpy as np, pandas as pd
    out = {}
    # ---------- book daily returns, by side and regime ----------
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True)
            b["day"] = b["ts"].dt.floor("D")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["cret"] = b["close"].pct_change().shift(-1)
            b["pnl"] = b["pos"] * b["cret"]
            b["coin"] = coin; b["w"] = w
            b["year"] = b["ts"].dt.year
            b["reg"] = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            rows.append(b[["coin","w","year","day","pos","cret","pnl","reg","regime_trend","regime_agitation","forecast","close"]])
    B = pd.concat(rows)
    B = B.dropna(subset=["cret"])
    B["side"] = np.where(B.pos > 0, "long", np.where(B.pos < 0, "short", "flat"))
    meanc = B["cret"].mean()
    g = B.groupby("side").agg(coin_days=("pnl","size"), mean_pnl_bps=("pnl", lambda x: x.mean()*1e4),
                              sum_pnl=("pnl","sum"), mean_coinret_bps=("cret", lambda x: x.mean()*1e4))
    out["by_side_position"] = g
    g2 = B[B.side!="flat"].groupby(["regime_trend","side"]).agg(n=("pnl","size"), mean_pnl_bps=("pnl", lambda x: x.mean()*1e4),
                         sum_pnl=("pnl","sum"), coin_bps=("cret", lambda x: x.mean()*1e4))
    out["by_trend_side"] = g2
    g3 = B[B.side!="flat"].groupby(["regime_agitation","side"]).agg(n=("pnl","size"), mean_pnl_bps=("pnl", lambda x: x.mean()*1e4), sum_pnl=("pnl","sum"))
    out["by_agit_side"] = g3
    g4 = B[B.side!="flat"].groupby(["year","side"]).agg(n=("pnl","size"), sum_pnl=("pnl","sum"))
    out["by_year_side"] = g4.unstack()
    # book daily (equal mean over coins of pnl)
    D = B.groupby(["w","day"]).agg(r=("pnl","mean"), h=("cret","mean")).reset_index()
    out["book_sharpe"] = float(D.r.mean()/D.r.std()*np.sqrt(365))
    out["hold_sharpe"] = float(D.h.mean()/D.h.std()*np.sqrt(365))
    # drawdown
    D = D.sort_values(["w","day"]).reset_index(drop=True)
    eq = (1+D.r).cumprod(); dd = eq/eq.cummax()-1
    D["dd"] = dd
    out["max_dd"] = float(dd.min())
    # worst 30-day stretches: which side lost
    D["roll30"] = D.r.rolling(30).sum()
    i = D.roll30.idxmin()
    seg = D.iloc[max(0,i-29):i+1]
    segB = B.merge(seg[["w","day"]], on=["w","day"])
    out["worst30_side_sum"] = segB.groupby("side")["pnl"].sum()
    out["worst30_trend"] = segB[segB.side!="flat"].groupby(["regime_trend","side"])["pnl"].sum()
    # ---------- case level: 10-bar grid signed forward returns ----------
    cases = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            mv3 = b["close"]/b["close"].shift(3)-1
            for t in range(0, n-10, 10):
                f = b["forecast"].iloc[t]
                if f == 0 or pd.isna(f): continue
                r = c[t+10]/c[t]-1
                cases.append(dict(coin=coin,w=w,f=f,side="long" if f>0 else "short",r=r,
                                  trend=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t],
                                  mv3=mv3.iloc[t], year=pd.to_datetime(b["timestamp"].iloc[t]).year))
    # holding grid
    hold = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            c = b["close"].values
            for t in range(0, len(b)-10, 10):
                hold.append(dict(coin=coin, r=c[t+10]/c[t]-1, trend=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t]))
    H = pd.DataFrame(hold)
    drift = H.groupby("coin").r.mean()
    C = pd.DataFrame(cases)
    C["drift"] = C.coin.map(drift)
    C["sx"] = np.sign(C.f)*(C.r-C.drift)
    C["stot"] = np.sign(C.f)*C.r
    C["absf"] = C.f.abs()
    def agg(x):
        return pd.Series(dict(n=len(x), mean_sx=x.sx.mean(), t=x.sx.mean()/(x.sx.std()/np.sqrt(len(x))) if len(x)>2 else np.nan, mean_tot=x.stot.mean()))
    out["cases_side"] = C.groupby("side").apply(agg)
    out["cases_trend_side"] = C.groupby(["trend","side"]).apply(agg)
    out["cases_ag_side"] = C.groupby(["ag","side"]).apply(agg)
    C["fq"] = pd.qcut(C.absf, 3, labels=["lo","mid","hi"])
    out["cases_fq_side"] = C.groupby(["fq","side"]).apply(agg)
    C["mq"] = pd.qcut(C.mv3.abs(), 3, labels=["small","mid","big"])
    out["cases_mv3_side"] = C.groupby(["mq","side"]).apply(agg)
    out["hold_by_trend"] = H.groupby("trend").r.agg(["size","mean"])
    out["cases_year"] = C.groupby("year").apply(agg)
    return out
