import numpy as np, pandas as pd

def explore(data):
    out={}
    for H in [3,7]:
        rows=[]
        for coin,ws in data["bars"].items():
            for w,b in ws.items():
                b=b.sort_values("timestamp").reset_index(drop=True)
                c=b["close"].astype(float); r1=c.pct_change()
                vol=r1.rolling(20,min_periods=10).std()
                vol60=r1.rolling(60,min_periods=30).std()
                r20=c/c.shift(20)-1
                rows.append(pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"vol":vol,"vol60":vol60,"r20":r20,
                    "fwd":c.shift(-H)/c-1,"trend":b["regime_trend"],"agit":b["regime_agitation"],
                    "day":pd.to_datetime(b["timestamp"]).dt.floor("D")}))
        A=pd.concat(rows)
        g=A[(A.pos%H==0)&A.fwd.notna()].copy()
        g["ex"]=g.fwd-g.coin.map(g.groupby("coin").fwd.mean())
        g["s"]=g.ex/g.coin.map(g.groupby("coin").fwd.std())
        for v in ["vol","vol60"]:
            q=g.dropna(subset=[v]).copy()
            q["rk"]=q.groupby("coin")[v].rank(pct=True)-0.5
            def slope(x):
                if len(x)<20: return pd.Series({"n":len(x),"days":x.day.nunique(),"slope_s":np.nan,"t":np.nan})
                X=x.rk-x.rk.mean(); y=x.s-x.s.mean()
                b_=(X*y).sum()/(X*X).sum(); e=y-b_*X
                sc=(X*e).groupby(x.day).sum()
                se=np.sqrt((sc**2).sum())/(X*X).sum()
                return pd.Series({"n":len(x),"days":x.day.nunique(),"slope_s":b_,"t":b_/se})
            out[f"H{H} {v} rank slope all"]=slope(q)
            out[f"H{H} {v} slope by window"]=q.groupby("w").apply(slope)
            out[f"H{H} {v} slope by trend"]=q.groupby("trend").apply(slope)
            out[f"H{H} {v} slope by agit"]=q.groupby("agit").apply(slope)
            out[f"H{H} {v} slope by coin"]=q.groupby("coin").apply(slope)
    return out
