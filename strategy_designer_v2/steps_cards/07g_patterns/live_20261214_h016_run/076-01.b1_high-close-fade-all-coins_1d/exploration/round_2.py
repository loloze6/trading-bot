def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float)
            allr.append((c.shift(-1)/c-1).dropna())
        drift = pd.concat(allr).mean()
        for w, df in wins.items():
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"])
            c = d["close"].astype(float); h = d["high"].astype(float); l = d["low"].astype(float); o = d["open"].astype(float)
            rng = h-l
            d["clv"] = np.where(rng>0, 2*(c-l)/rng-1, np.nan)
            d["nxt"] = c.shift(-1)/c-1
            d["nxt3"] = c.shift(-3)/c-1
            d["ex_short"] = -(d["nxt"]-drift)
            d["ex_short3"] = -(d["nxt3"]-3*drift)
            r1 = c/c.shift(1)-1
            vol20 = r1.rolling(20).std()
            d["r1z"] = r1/vol20
            d["r5z"] = (c/c.shift(5)-1)/(vol20*np.sqrt(5))
            d["r3z"] = (c/c.shift(3)-1)/(vol20*np.sqrt(3))
            d["gap_hi_vol"] = (h-c)/c/vol20   # distance close below high, in daily vol units
            d["day"] = d["timestamp"].dt.floor("D")
            d["coin"]=coin; d["win"]=w
            d["ca"]=(d["regime_trend"]=="choppy")&(d["regime_agitation"]=="agitated")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    CA = A[A["ca"] & A["nxt"].notna()].copy()
    def tday(sub, col="ex_short"):
        sub=sub[sub[col].notna()]
        n=len(sub)
        if n<3: return (np.nan,np.nan,n,0)
        m=sub[col].mean()
        dev=sub.assign(dv=sub[col]-m).groupby("day")["dv"].sum(); D=len(dev)
        se=np.sqrt((dev**2).sum()*D/(D-1))/n if D>1 else np.nan
        return (m*1e4, m/se, n, D)
    out={}
    sub=CA[CA["clv"].notna()]
    q=pd.qcut(sub["clv"].rank(method="first"),10,labels=False)
    out["clv_deciles"]=pd.DataFrame([dict(dec=k,clv=sub["clv"][q==k].mean(),**dict(zip(["bps","t","n","D"],tday(sub[q==k])))) for k in range(10)]).round(3)
    out["clv_deciles_3d"]=pd.DataFrame([dict(dec=k,**dict(zip(["bps","t","n","D"],tday(sub[q==k],"ex_short3")))) for k in range(10)]).round(3)
    # interaction: high close (clv>0) x r5z halves / r1z halves
    hi=CA[CA["clv"]>0].copy()
    for f in ["r1z","r3z","r5z","gap_hi_vol"]:
        s=hi[hi[f].notna()]
        qq=pd.qcut(s[f].rank(method="first"),3,labels=False)
        out["hiclose_by_"+f]=pd.DataFrame([dict(q=k,fm=s[f][qq==k].mean(),**dict(zip(["bps","t","n","D"],tday(s[qq==k])))) for k in range(3)]).round(3)
    # combined score: clv * r3z positive part, graded
    CA["score"]=CA["clv"].clip(lower=0)*CA["r3z"].clip(lower=0)
    s=CA[CA["score"]>0]
    qq=pd.qcut(s["score"].rank(method="first"),3,labels=False)
    out["score_terciles"]=pd.DataFrame([dict(q=k,**dict(zip(["bps","t","n","D"],tday(s[qq==k])))) for k in range(3)]).round(3)
    r,p=stats.spearmanr(s["score"],s["ex_short"]); out["score_spearman"]=f"rho {r:.3f} p {p:.4f} n {len(s)}"
    # top clv quintile consistency by window and by coin
    top=sub[q>=8]
    out["top_clv_by_coin"]=pd.DataFrame([dict(c=k,**dict(zip(["bps","t","n","D"],tday(g)))) for k,g in top.groupby("coin")]).round(3)
    wt=top.groupby("win")["ex_short"].mean()
    out["top_clv_windows_pos_share"]=f"{(wt>0).mean():.2f} of {len(wt)} windows positive"
    # same top-decile test in other regimes for comparison
    tab=[]
    O=A[A["nxt"].notna() & A["clv"].notna() & A["regime_trend"].ne("unknown") & A["regime_agitation"].ne("unknown")]
    for (tr,ag),g in O.groupby(["regime_trend","regime_agitation"]):
        qg=pd.qcut(g["clv"].rank(method="first"),5,labels=False)
        tab.append(dict(reg=tr+"_"+ag,**dict(zip(["bps","t","n","D"],tday(g[qg==4])))))
    out["top_clv_quintile_by_regime"]=pd.DataFrame(tab).round(3)
    return out
