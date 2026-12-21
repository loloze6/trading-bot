def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"]); b["day"] = b["ts"].dt.floor("D")
            b["nxt"] = b["close"].shift(-1) / b["close"] - 1
            b["ret1"] = b["close"].pct_change()
            sd = b["ret1"].rolling(20).std()
            b["shock"] = b["ret1"].abs() / sd
            b["sign"] = np.sign(b["ret1"])
            b["coin"] = coin; b["w"] = w; b["wnum"] = int(w[1:])
            b["vol60"] = b["ret1"].rolling(60).std()*np.sqrt(365)
            rows.append(b[["coin","w","wnum","day","nxt","ret1","shock","sign","vol60",
                           "postRebalance_current_allocation","regime_trend","regime_agitation"]])
    B = pd.concat(rows).dropna(subset=["nxt","shock","vol60"])
    drift = B.groupby("coin")["nxt"].mean()
    B["ex"] = B["nxt"] - B["coin"].map(drift)
    B["q"] = B.groupby("coin")["shock"].transform(lambda s: pd.qcut(s.rank(method="first"),5,labels=False))
    B["base"] = (0.382/B["vol60"]).clip(upper=2)
    B["alloc"] = B["postRebalance_current_allocation"]
    # gain by quintile of the actual book, and in deep-fall windows
    B["pg"] = B["alloc"]*B["nxt"]
    out["book_gain_by_q"] = B.groupby("q").agg(n=("pg","count"),pg=("pg","mean"),alloc=("alloc","mean"),ex=("ex","mean"))
    dd = B[B.wnum.isin([7,11])]
    out["ddwin_gain_by_q"] = dd.groupby("q").agg(n=("pg","count"),pg_sum=("pg","sum"),ex=("ex","mean"))
    # variants
    med = B.groupby("coin")["shock"].transform("median")
    def run(f, name, mask=None):
        a = B["base"]*f
        if mask is not None: a = a.where(mask, 0)
        a = a.clip(upper=2)
        turn = a.groupby([B.coin,B.w]).diff().abs().fillna(a)
        g = a*B["nxt"] - turn*0.0014
        D = g.groupby(B.day).mean().sort_index()
        v=(1+D).cumprod(); mdd=(v/v.cummax()-1).min()
        yr = v.iloc[-1]**(365/len(D))-1
        sh = D.mean()/D.std()*np.sqrt(365)
        return {"sharpe":sh,"yr":yr,"mdd":mdd,"calmar":yr/abs(mdd),"pos_share":(a>0).mean(),"turn":turn.mean()}
    f0 = (B["shock"]/B.groupby("coin")["shock"].transform("mean")).clip(upper=4)/2
    fx = ((B["shock"]-med)/med).clip(lower=0, upper=4)/2
    V = {}
    V["level_all"] = run(f0,"")
    V["excess_over_median"] = run(fx,"")
    V["excess_not_falling"] = run(fx,"", B.regime_trend!="falling")
    V["excess_agitated"] = run(fx,"", B.regime_agitation=="agitated")
    V["level_agitated"] = run(f0,"", B.regime_agitation=="agitated")
    V["excess_down_only"] = run(fx,"", B.sign<0)
    V["hold_all"] = run(pd.Series(0.5,index=B.index),"")
    V["hold_agitated"] = run(pd.Series(0.5,index=B.index),"", B.regime_agitation=="agitated")
    out["variants"] = pd.DataFrame(V).T
    # condition check: agitated without big shock vs with
    out["ex_agit_x_top"] = B.groupby([B.regime_agitation, B.q>=3])["ex"].agg(["mean","count"])
    # slope t in agitated vs calm, day-clustered
    res={}
    for k,g in B.groupby("regime_agitation"):
        x=g.shock-g.shock.mean(); s=(x*g.ex).groupby(g.day).sum()
        res[k]={"slope":np.polyfit(g.shock,g.ex,1)[0],"t":s.mean()/s.std()*np.sqrt(len(s)),"days":len(s)}
    out["slope_by_agit"]=pd.DataFrame(res).T
    return out
