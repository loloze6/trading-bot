def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows=[]
    allret={h:[] for h in (1,3,5,10,20)}
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values
            n=len(b)
            for h in allret:
                g=np.arange(0,n-h,h)
                allret[h]+=list(c[g+h]/c[g]-1)
            fa=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            # age of the falling agitated stretch within window
            age=np.zeros(n);k=0
            for i in range(n):
                k=k+1 if fa[i] else 0; age[i]=k
            # raw below_age from components
            raw=np.full(n,np.nan)
            col=b.get("debug_info.components")
            if col is not None:
                for i,v in enumerate(col.values):
                    try:
                        d=v if isinstance(v,dict) else (json.loads(v) if isinstance(v,str) else None)
                    except Exception:
                        try: d=ast.literal_eval(v)
                        except Exception: d=None
                    if isinstance(d,dict) and "below_age" in d:
                        x=d["below_age"]
                        if isinstance(x,dict): raw[i]=x.get("last_history_value",np.nan)
            hi90=pd.Series(c).rolling(90,min_periods=30).max().values
            depth=1-c/hi90
            r20=np.full(n,np.nan); r20[20:]=c[20:]/c[:-20]-1
            for i in range(0,n,5):
                if not fa[i]: continue
                rec=dict(coin=coin,w=w,year=pd.Timestamp(b["timestamp"].iloc[i]).year,age=age[i],below=-raw[i] if not np.isnan(raw[i]) else np.nan,
                         fc=float(b["forecast"].iloc[i]),depth=depth[i],r20=r20[i],day=i)
                for h in (1,3,5,10,20):
                    rec[f"f{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    drift={h:np.nanmean(allret[h]) for h in allret}
    out={}
    out["drift"]=pd.Series(drift)
    out["n_by_coin"]=df.groupby("coin").size()
    def tab(key,bins):
        d=df.copy(); d["bin"]=pd.qcut(d[key],bins,duplicates="drop")
        g=d.groupby("bin")
        return pd.DataFrame({h:g[f"f{h}"].mean()-drift[h] for h in (1,3,5,10,20)}).assign(n=g.size(),keymean=g[key].mean())
    out["by_stretch_age"]=tab("age",4)
    out["by_below200_age"]=tab("below",4)
    out["by_depth"]=tab("depth",4)
    out["by_r20"]=tab("r20",4)
    cor={}
    for k in ("age","below","depth","r20","fc"):
        for h in (5,10,20):
            s=df[[k,f"f{h}"]].dropna()
            if len(s)>10:
                r,p=stats.spearmanr(s[k],s[f"f{h}"]); cor[f"{k}_f{h}"]=f"rho {r:.3f} n {len(s)}"
    out["spearman"]=pd.Series(cor)
    g=df.groupby("coin")
    out["coin_ex5_ex10"]=pd.DataFrame({"ex5":g.f5.mean()-drift[5],"ex10":g.f10.mean()-drift[10],"ex20":g.f20.mean()-drift[20],"n":g.size()})
    g=df.groupby("year")
    out["year_ex5_ex20"]=pd.DataFrame({"ex5":g.f5.mean()-drift[5],"ex20":g.f20.mean()-drift[20],"n":g.size()})
    for h in (5,10,20):
        s=df[f"f{h}"].dropna()-drift[h]
        out[f"all_ex{h}"]=f"mean {s.mean():.4f} t {s.mean()/s.std()*np.sqrt(len(s)):.2f} n {len(s)}"
    return out
