def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # per coin-day table with regime at day's last bar, allocation, forecast
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            b["nxt"] = b["close"].shift(-1) / b["close"] - 1
            b["ret1"] = b["close"].pct_change()
            sd = b["ret1"].rolling(20).std()
            b["shock"] = b["ret1"].abs() / sd
            b["sign"] = np.sign(b["ret1"])
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["coin"] = coin; b["w"] = w
            b["wnum"] = int(w[1:])
            rows.append(b[["coin","w","wnum","day","close","nxt","ret1","shock","sign","r20","forecast",
                           "postRebalance_current_allocation","postRebalance_total_value",
                           "regime_trend","regime_agitation"]])
    B = pd.concat(rows)
    # coin drift over all windows
    drift = B.groupby("coin")["nxt"].mean()
    B["ex"] = B["nxt"] - B["coin"].map(drift)
    # book daily returns per coin
    B["bv"] = B["postRebalance_total_value"]
    B["bret"] = B.groupby(["coin","w"])["bv"].pct_change()
    D = B.groupby("day").agg(bret=("bret","mean"), cret=("ret1","mean"), wnum=("wnum","min")).dropna()
    D = D.sort_index()
    v = (1+D["bret"]).cumprod(); dd = v/v.cummax()-1
    out["book_mean_std_days"] = pd.Series({"mean":D.bret.mean(),"std":D.bret.std(),"n":len(D),"maxdd":dd.min()})
    # deepest falls: find troughs, report windows and regime mix
    # identify drawdown episodes
    ep = (dd<0).astype(int); grp=(ep.diff()!=0).cumsum()
    E=[]
    for g, s in dd.groupby(grp):
        if s.min()<-0.12:
            days=s.index
            sub=B[B.day.isin(days)]
            E.append({"window":D.loc[days,"wnum"].iloc[0],"depth":s.min(),"days":len(s),
                      "coin_ret_sum":D.loc[days,"cret"].sum(),
                      "alloc_mean":sub["postRebalance_current_allocation"].mean(),
                      "falling_share":(sub.regime_trend=="falling").mean(),
                      "rising_share":(sub.regime_trend=="rising").mean(),
                      "agit_share":(sub.regime_agitation=="agitated").mean()})
    out["dd_episodes"]=pd.DataFrame(E).sort_values("depth").head(15)
    # book return by regime (coin-day, next-day position return)
    B["pg"] = B["postRebalance_current_allocation"]*B["nxt"]
    out["by_regime"] = B.groupby(["regime_trend","regime_agitation"]).agg(
        n=("pg","count"), pos_gain=("pg","mean"), alloc=("postRebalance_current_allocation","mean"),
        nxt=("nxt","mean"), ex=("ex","mean"))
    # graded effect: shock quintile x trend
    B2 = B.dropna(subset=["shock","ex"]).copy()
    B2["q"] = B2.groupby("coin")["shock"].transform(lambda s: pd.qcut(s.rank(method="first"),5,labels=False))
    out["ex_by_q_trend"] = B2.pivot_table(index="q",columns="regime_trend",values="ex",aggfunc="mean")
    out["ex_by_q_agit"] = B2.pivot_table(index="q",columns="regime_agitation",values="ex",aggfunc="mean")
    out["ex_by_q_sign"] = B2.pivot_table(index="q",columns="sign",values="ex",aggfunc="mean")
    # slope t per trend
    res={}
    for key, g in B2.groupby("regime_trend"):
        dsum = g.groupby("day").apply(lambda x: pd.Series({"xy":((x.shock-B2.shock.mean())*x.ex).sum()}))
        sl = np.polyfit(g.shock, g.ex, 1)[0]
        res[key]={"slope":sl,"n":len(g),"t_cl":dsum.xy.mean()/dsum.xy.std()*np.sqrt(len(dsum))}
    out["slope_by_trend"]=pd.DataFrame(res).T
    # alloc vs forecast
    out["alloc_desc"]=B["postRebalance_current_allocation"].describe()
    out["forecast_desc"]=B["forecast"].describe()
    return out
