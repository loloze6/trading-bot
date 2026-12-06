import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out={}
    for H in (3,5,10):
        rows=[]
        for coin,wins in data["bars"].items():
            allr=[]
            for w,b in wins.items():
                c=b["close"].values
                for i in range(0,len(c)-H,H):
                    allr.append(c[i+H]/c[i]-1)
            dr=np.mean(allr) if allr else 0
            for w,b in wins.items():
                b=b.reset_index(drop=True)
                c=b["close"]; rng=b["high"]-b["low"]
                f=pd.DataFrame({
                  "above_low":(c-c.rolling(30,min_periods=15).min())/rng.rolling(30,min_periods=15).mean(),
                  "depth":(c.rolling(30,min_periods=15).max()-c)/rng.rolling(30,min_periods=15).mean(),
                  "ret10":c.pct_change(10)})
                f["ex"]=c.shift(-H)/c-1-dr
                f["cc"]=((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")).values
                f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
                f["pos"]=np.arange(len(b)); f["coin"]=coin; f["win"]=w
                f["yr"]=pd.to_datetime(b["timestamp"]).dt.year
                rows.append(f)
        df=pd.concat(rows)
        g=df[(df.pos%H==0)&df.cc].dropna(subset=["ex","above_low"])
        res=[]
        for ft in ["above_low","depth","ret10"]:
            s=g.dropna(subset=[ft])
            x=s[ft]-s[ft].mean(); y=s.ex
            b1=(x*y).sum()/(x*x).sum(); e=y-y.mean()-b1*x
            se=np.sqrt(((x*e).groupby(s.day).sum()**2).sum())/(x*x).sum()
            q=pd.qcut(s[ft].rank(method="first"),3,labels=False)
            m=s.groupby(q).ex.mean()
            res.append(dict(feat=ft,n=len(s),days=s.day.nunique(),t_cl=b1/se,lo=m.iloc[0],mid=m.iloc[1],hi=m.iloc[2]))
        out[f"H{H}_features"]=pd.DataFrame(res).set_index("feat").round(4)
        if H==5:
            q=pd.qcut(g.above_low.rank(method="first"),2,labels=["near_low","far"])
            out["H5_above_low_half_by_coin"]=g.groupby(["coin",q]).ex.agg(["count","mean"]).unstack().round(4)
            out["H5_above_low_half_by_year"]=g.groupby(["yr",q]).ex.agg(["count","mean"]).unstack().round(4)
            # all overlapping cc bars, spearman per coin
            a=df[df.cc].dropna(subset=["ex","above_low"])
            out["H5_overlap_spearman_by_coin"]=a.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"rho":stats.spearmanr(s.above_low,s.ex)[0]})).round(3)
    return out
