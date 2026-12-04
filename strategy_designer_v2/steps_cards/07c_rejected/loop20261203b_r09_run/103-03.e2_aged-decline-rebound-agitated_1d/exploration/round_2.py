def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    allret={h:[] for h in (5,10,20)}
    fcinfo=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values
            n=len(b)
            for h in allret:
                g=np.arange(0,n-h,h)
                allret[h]+=list(c[g+h]/c[g]-1)
            fa=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            fl=(b["regime_trend"]=="falling").values
            ag=(b["regime_agitation"]=="agitated").values
            def runage(m):
                a=np.zeros(n);k=0
                for i in range(n):
                    k=k+1 if m[i] else 0; a[i]=k
                return a
            age=runage(fa); fage=runage(fl); aage=runage(ag)
            # left-censored: stretch started at window start
            cens=np.zeros(n,bool)
            for i in range(n):
                cens[i]=fa[i] and age[i]==i+1
            hi90=pd.Series(c).rolling(90,min_periods=30).max().values
            depth=1-c/hi90
            lo=pd.Series(c).rolling(90,min_periods=10).min().values
            # days since the 90-day low (lower bound)
            dsl=np.full(n,np.nan)
            for i in range(n):
                s=max(0,i-89); j=s+int(np.argmin(c[s:i+1])); dsl[i]=i-j
            for i in range(0,n,5):
                if not fa[i]: continue
                rec=dict(coin=coin,w=w,ts=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),age=age[i],fage=fage[i],aage=aage[i],
                         cens=cens[i],fc=float(b["forecast"].iloc[i]),depth=depth[i],dsl=dsl[i])
                for h in (5,10,20):
                    rec[f"f{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    drift={h:np.mean(allret[h]) for h in allret}
    for h in (5,10,20): df[f"x{h}"]=df[f"f{h}"]-drift[h]
    out={}
    out["fc_desc"]=df["fc"].describe()
    out["corr_fc_age"]=f"spearman fc~age {stats.spearmanr(df.fc,df.age)[0]:.3f}, fc~fage {stats.spearmanr(df.fc,df.fage)[0]:.3f}"
    out["censored_share"]=float(df.cens.mean())
    # day-clustered OLS t of slope of x on age
    def clus(y,X,day):
        X=np.column_stack([np.ones(len(y))]+X); b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b
        XtXi=np.linalg.inv(X.T@X); M=np.zeros((X.shape[1],X.shape[1]))
        for d in np.unique(day):
            m=day==d; s=X[m].T@e[m]; M+=np.outer(s,s)
        G=len(np.unique(day)); N,K=X.shape
        V=XtXi@M@XtXi*G/(G-1)*(N-1)/(N-K)
        return b, b/np.sqrt(np.diag(V)), N, G
    res={}
    for h in (5,10,20):
        for key in ("age","fage","aage","fc"):
            s=df[[key,f"x{h}","ts"]].dropna()
            sd=s[key].std()
            b,t,N,G=clus(s[f"x{h}"].values,[s[key].values/sd],s.ts.values)
            res[f"{key}_x{h}"]=f"slope/sd {b[1]:.4f} t {t[1]:.2f} N {N} days {G}"
        s=df[["age","depth",f"x{h}","ts"]].dropna()
        b,t,N,G=clus(s[f"x{h}"].values,[s.age.values/s.age.std(),s.depth.values/s.depth.std()],s.ts.values)
        res[f"age+depth_x{h}"]=f"age {b[1]:.4f} t {t[1]:.2f}; depth {b[2]:.4f} t {t[2]:.2f}; N {N}"
        s=df[["age","dsl",f"x{h}","ts"]].dropna()
        b,t,N,G=clus(s[f"x{h}"].values,[s.age.values/s.age.std(),s.dsl.values/s.dsl.std()],s.ts.values)
        res[f"age+dsl_x{h}"]=f"age {b[1]:.4f} t {t[1]:.2f}; dsl {b[2]:.4f} t {t[2]:.2f}; N {N}"
    out["clustered"]=pd.Series(res)
    # young vs old split at median age
    med=df.age.median(); wl={}
    for h in (5,10,20):
        o=df[df.age>med][f"x{h}"].dropna(); y=df[df.age<=med][f"x{h}"].dropna()
        tt=stats.ttest_ind(o,y,equal_var=False)
        wl[h]=f"old {o.mean():.4f} (n {len(o)}) young {y.mean():.4f} (n {len(y)}) Welch t {tt.statistic:.2f}"
    out["old_minus_young"]=pd.Series(wl)
    out["median_age"]=float(med)
    # per coin age correlation
    pc={}
    for coin,g in df.groupby("coin"):
        for h in (5,10):
            s=g[["age",f"x{h}"]].dropna()
            if len(s)>4: pc[f"{coin}_x{h}"]=f"rho {stats.spearmanr(s.age,s[f'x{h}'])[0]:.2f} n {len(s)}"
    out["per_coin"]=pd.Series(pc)
    # uncensored only
    u=df[~df.cens]
    uc={}
    for h in (5,10,20):
        s=u[["age",f"x{h}"]].dropna()
        uc[h]=f"rho {stats.spearmanr(s.age,s[f'x{h}'])[0]:.3f} n {len(s)}"
    out["uncensored_age_rho"]=pd.Series(uc)
    df["yr"]=df.ts.str[:4]
    out["year_age_rho_x10"]=df.groupby("yr").apply(lambda g: pd.Series({"rho":stats.spearmanr(g.age,g.x10,nan_policy="omit")[0],"n":g.x10.notna().sum()}))
    return out
