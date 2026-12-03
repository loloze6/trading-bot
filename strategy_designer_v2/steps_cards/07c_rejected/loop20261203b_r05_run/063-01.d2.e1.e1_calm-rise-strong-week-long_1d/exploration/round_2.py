def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df[["timestamp","close","regime_trend","regime_agitation"]].copy().reset_index(drop=True)
            fc = "debug_info.components.week_rise_in_swings.post_pipeline_value"
            d["fc"] = df[fc].values if fc in df.columns else np.nan
            d["raw"] = df["debug_info.components.week_rise_in_swings.last_history_value"].values if "debug_info.components.week_rise_in_swings.last_history_value" in df.columns else np.nan
            r1 = d["close"].pct_change()
            vol = r1.rolling(30).std()
            d["z1"] = r1/vol
            d["z5"] = (d["close"]/d["close"].shift(5)-1)/(vol*np.sqrt(5))
            for h in [5,10]:
                d[f"f{h}"] = d["close"].shift(-h)/d["close"]-1
            d["pos"] = np.arange(len(d)); d["coin"]=coin; d["win"]=w
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            d["dayk"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A["rc"] = (A.regime_trend=="rising")&(A.regime_agitation=="calm")
    out = {}
    def clt(s, x, y):
        X = np.column_stack([np.ones(len(s)), s[x].values]); Y = s[y].values
        b = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X@b
        XtXi = np.linalg.inv(X.T@X); meat = np.zeros((2,2))
        g = s["dayk"].values; G=0
        for k in pd.unique(g):
            m = g==k; u = X[m].T@e[m]; meat += np.outer(u,u); G+=1
        n=len(s); c = G/(G-1)*(n-1)/(n-2)
        V = c*XtXi@meat@XtXi
        return b[1]/np.sqrt(V[1,1]), G
    res=[]; yr=[]; cn=[]
    for h in [5,10]:
        G = A[(A.pos % h)==0].dropna(subset=[f"f{h}"]).copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        R = G[G.rc]
        for nm, s, x in [("z5 all", R, "z5"), ("z5>0", R[R.z5>0], "z5"), ("fc>0", R[R.fc>0], "fc"),
                         ("fc all", R, "fc"), ("raw all", R, "raw"), ("z5 noXRP", R[R.coin!="XRPUSD"], "z5"),
                         ("z1 all", R, "z1"), ("z1 noXRP", R[R.coin!="XRPUSD"], "z1")]:
            s = s.dropna(subset=[x,"ex"])
            if len(s)<15: continue
            t,g = clt(s,x,"ex")
            res.append({"h":h,"set":nm,"n":len(s),"days":g,"clust_t":round(t,2),"mean_ex%":round(s.ex.mean()*100,2),
                        "corr_z5_fc":round(s[["z5","fc"]].corr().iloc[0,1],2) if s.fc.notna().sum()>5 else np.nan})
        s = R.dropna(subset=["z5","ex"])
        s = s.assign(hi=s.z5>s.z5.median())
        for y,g in s.groupby("year"):
            if len(g)<6: continue
            yr.append({"h":h,"year":y,"n":len(g),"ex_hi%":round(g[g.hi].ex.mean()*100,2),"ex_lo%":round(g[~g.hi].ex.mean()*100,2),"corr":round(g[["z5","ex"]].corr().iloc[0,1],2)})
        A2 = G.dropna(subset=["z5","ex"])
        A2 = A2.assign(q=pd.qcut(A2.z5,4,labels=False))
        for reg, s2 in [("rc",A2[A2.rc]),("rising",A2[A2.regime_trend=="rising"]),("risingAgit",A2[(A2.regime_trend=="rising")&(A2.regime_agitation=="agitated")]),("notrising",A2[A2.regime_trend!="rising"])]:
            m = s2.groupby("q")["ex"].agg(["mean","count"])
            cn.append({"h":h,"reg":reg,**{f"q{int(k)}%":round(v*100,2) for k,v in m["mean"].items()},"n":int(m["count"].sum())})
    out["clustered"]=pd.DataFrame(res); out["by_year_rc"]=pd.DataFrame(yr); out["quartiles_by_regime"]=pd.DataFrame(cn)
    return out
