def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []; allr = {}
    for coin, wins in data["bars"].items():
        acc = {h: [] for h in (1,3,5)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c=b["close"].values; hi=b["high"].values; lo=b["low"].values; op=b["open"].values; v=b["volume"].values
            n=len(b)
            mr=pd.Series(hi-lo).shift(1).rolling(20).mean().values
            mv=pd.Series(v).shift(1).rolling(20).mean().values
            ph=pd.Series(hi).shift(1).rolling(20).max().values
            for h in (1,3,5):
                for i in range(0,n-h,h): acc[h].append(c[i+h]/c[i]-1)
            for i in range(0,n):
                if not ((b["regime_trend"].iat[i]=="rising") and (b["regime_agitation"].iat[i]=="agitated")): continue
                if np.isnan(ph[i]) or not hi[i]>ph[i]: continue
                r={"coin":coin,"win":w,"pos":i,"day":str(b["timestamp"].iat[i])[:10],
                   "wick":(hi[i]-max(op[i],c[i]))/mr[i],"wickfrac":(hi[i]-max(op[i],c[i]))/(hi[i]-lo[i]) if hi[i]>lo[i] else np.nan,
                   "clpos":(c[i]-lo[i])/(hi[i]-lo[i]) if hi[i]>lo[i] else np.nan,"vol":v[i]/mv[i],
                   "g3": i%3==0}
                for h in (1,3,5): r[f"r{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(r)
        allr[coin]={h:np.mean(acc[h]) for h in acc}
    df=pd.DataFrame(rows)
    for h in (1,3,5): df[f"u{h}"]=df[f"r{h}"]-df.coin.map(lambda k: allr[k][h])
    df["prod"]=df.wick*df.vol
    out={}
    def ct(g,col):
        x=g[["day",col]].dropna()
        if len(x)<3: return pd.Series({"n":len(x),"days":x.day.nunique(),"mean%":np.nan,"t_day":np.nan})
        s=x.groupby("day")[col].sum(); G=len(s)
        se=np.sqrt((s-s.mean()*0).pow(2).sum()*0+((s- x[col].mean()*x.groupby("day").size())**2).sum())/len(x)*np.sqrt(G/(G-1))
        return pd.Series({"n":len(x),"days":G,"mean%":100*x[col].mean(),"t_day":x[col].mean()/se})
    grid=df[df.g3]
    tab={}
    tab["grid_all"]=ct(grid,"u3")
    for q,lab in [("prod","prod"),("wick","wick"),("wickfrac","wickfrac"),("clpos","clpos")]:
        qq=pd.qcut(df[q].rank(method="first"),4,labels=False)
        for k in range(4):
            tab[f"{lab}_Q{k+1}_u3"]=ct(df[qq==k],"u3")
    dec=df[df.prod>=df["prod"].quantile(0.9)]
    tab["prod_top10_u1"]=ct(dec,"u1"); tab["prod_top10_u3"]=ct(dec,"u3"); tab["prod_top10_u5"]=ct(dec,"u5")
    rej=df[(df.clpos<0.5)]
    tab["close_lower_half_u1"]=ct(rej,"u1");tab["close_lower_half_u3"]=ct(rej,"u3");tab["close_lower_half_u5"]=ct(rej,"u5")
    rejv=rej[rej.vol>1]
    tab["lowerhalf_heavyvol_u3"]=ct(rejv,"u3")
    out["groups"]=pd.DataFrame(tab).T.round(3)
    # slope of u3 on prod, day clustered, within grid
    out["slopes_rank"]=pd.Series({f"{f}_u{h}":stats.spearmanr(df[f],df[f"u{h}"],nan_policy="omit")[0] for f in ["prod","wickfrac","clpos"] for h in (1,3,5)}).round(3)
    out["by_coin_lowerhalf_u3"]=rej.groupby("coin")["u3"].agg(["count","mean"]).round(4)
    out["by_win_lowerhalf_u3"]=rej.groupby("win")["u3"].agg(["count","mean"]).round(4)
    return out
