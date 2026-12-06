import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b.close; o=b.open; h=b.high; l=b.low
            b["ret1"] = c.pct_change()
            b["rv20"] = b.ret1.rolling(20, min_periods=10).std()
            b["r1s"] = b.ret1 / b.rv20
            for k in (3,5,10):
                b[f"r{k}s"] = (c/c.shift(k)-1)/(b.rv20*np.sqrt(k))
            rng=(h-l); r20=rng.rolling(20,min_periods=10).mean()
            b["lw"]=(np.minimum(o,c)-l)/r20
            b["dhigh20"] = c / h.rolling(20, min_periods=10).max() - 1
            b["pos"]=np.arange(len(b))
            for H in (1,2,3,5,10):
                b[f"f{H}"]=c.shift(-H)/c-1
            b["inreg"]=(b.regime_trend=="rising")&(b.regime_agitation=="agitated")
            b["alloc"]=b.postRebalance_current_allocation
            b["fc"]=b.forecast
            b["coin"]=coin; b["win"]=w
            b["yr"]=pd.to_datetime(b.timestamp).dt.year
            frames.append(b)
    A=pd.concat(frames,ignore_index=True)
    # coin drift per H over all windows grid
    for H in (1,2,3,5,10):
        g=A[A.pos%H==0].groupby("coin")[f"f{H}"].agg(["mean","std"])
        A[f"d{H}"]=A.coin.map(g["mean"]); A[f"s{H}"]=A.coin.map(g["std"])
    res={}
    for H in (1,2,3,5,10):
        G=A[(A.pos%H==0)&A.inreg].dropna(subset=[f"f{H}"]).copy()
        G["ex"]=G[f"f{H}"]-G[f"d{H}"]; G["st"]=G.ex/G[f"s{H}"]
        for s in ("r1s","r3s","r5s","r10s","dhigh20","lw"):
            d=G.dropna(subset=[s])
            sl=stats.linregress(d[s],d.st)
            res[(H,s)]={"n":len(d),"t":sl.slope/sl.stderr}
    out["scaled_ret_slopes"]=pd.DataFrame(res).T
    # r5s at H3 and H5: by window and coin, sign of slope
    for H in (3,5):
        G=A[(A.pos%H==0)&A.inreg].dropna(subset=[f"f{H}","r5s"]).copy()
        G["ex"]=G[f"f{H}"]-G[f"d{H}"]
        G["q"]=pd.qcut(G.r5s.rank(method="first"),3,labels=False)
        out[f"r5s_H{H}_terciles"]=G.groupby("q").ex.agg(["mean","count",lambda x:x.mean()/x.std()*np.sqrt(len(x))])
        def sl(d):
            if len(d)<8: return np.nan
            return stats.linregress(d.r5s,d.ex).slope
        out[f"r5s_H{H}_slope_by_window"]=G.groupby("win").apply(lambda d: pd.Series({"n":len(d),"slope":sl(d)}))
        out[f"r5s_H{H}_slope_by_coin"]=G.groupby("coin").apply(lambda d: pd.Series({"n":len(d),"slope":sl(d)}))
    # one-day reversal: next day by scaled ret1 quintile, by year
    R=A[A.inreg].dropna(subset=["f1","r1s"]).copy()
    R["ex"]=R.f1-R.d1
    R["q"]=pd.qcut(R.r1s,5,labels=False)
    out["r1s_quint_next_ex"]=R.groupby("q").ex.agg(["mean","count",lambda x:x.mean()/x.std()*np.sqrt(len(x))])
    out["r1s_quint_by_year"]=R.groupby(["yr","q"]).ex.mean().unstack()
    # book: daily return by held allocation tercile / forecast, in regime
    B=A[A.inreg].copy()
    B["gain"]=B.alloc*B.groupby(["coin","win"]).close.transform(lambda x:x.shift(-1)/x-1)
    B["fq"]=pd.qcut(B.fc.rank(method="first"),3,labels=False)
    out["book_gain_by_forecast_tercile"]=B.groupby("fq").agg(gain=("gain","mean"),alloc=("alloc","mean"),n=("gain","size"))
    # largest book days: what preceded
    B2=B.dropna(subset=["gain","r5s"])
    top=B2.gain.quantile(0.95); bot=B2.gain.quantile(0.05)
    out["before_extremes"]=pd.DataFrame({
        "big_gain":B2[B2.gain>=top][["r1s","r5s","dhigh20","lw","alloc"]].mean(),
        "big_loss":B2[B2.gain<=bot][["r1s","r5s","dhigh20","lw","alloc"]].mean(),
        "all":B2[["r1s","r5s","dhigh20","lw","alloc"]].mean()})
    return out
