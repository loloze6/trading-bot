def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            dr = b["close"].pct_change()
            b["z"] = dr/dr.rolling(30).std()
            b["r20"] = b["close"]/b["close"].shift(20)-1
            b["r20z"] = b["r20"]/(dr.rolling(30).std()*np.sqrt(20))
            b["ma50d"] = b["close"]/b["close"].rolling(50).mean()-1
            b["inreg"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["coin"]=c; b["w"]=w; b["i"]=np.arange(len(b))
            b["ts"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"]=b["ts"].dt.year
            for h in [5,10]:
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    def daycl_t(g, col):
        s = g.groupby("ts")[col].sum(); n = g.groupby("ts")[col].size()
        m = g[col].mean()
        dev = (g[col]-m).groupby(g.ts).sum()
        se = np.sqrt((dev**2).sum())/len(g)
        return m/se, g.ts.nunique()
    # 1. Regime itself: excess of in-regime cells over coin all-window drift
    res=[]
    for h in [5,10]:
        G = B[(B.i%h==0)&B[f"f{h}"].notna()].copy()
        mus = G.groupby("coin")[f"f{h}"].mean(); sds = G.groupby("coin")[f"f{h}"].std()
        G["ex"]=G[f"f{h}"]-G.coin.map(mus); G["exs"]=G.ex/G.coin.map(sds)
        for lab,g in [("rising calm",G[G.inreg]),("rising any",G[G.regime_trend=="rising"]),
                      ("rising agit",G[(G.regime_trend=="rising")&(G.regime_agitation=="agitated")]),("other",G[~G.inreg])]:
            t,nd = daycl_t(g,"ex")
            res.append({"h":h,"set":lab,"n":len(g),"ex_pct":g.ex.mean()*100,"strength":g.exs.mean(),"t_day":t,"days":nd})
    out["regime_excess"]=pd.DataFrame(res)
    # 2. z slope at h=5 across grid offsets, in regime
    res=[]
    for h in [5,10]:
        for off in range(h if h==5 else 5):
            G = B[((B.i-off)%h==0)&B[f"f{h}"].notna()].copy()
            mus = G.groupby("coin")[f"f{h}"].mean()
            G["ex"]=G[f"f{h}"]-G.coin.map(mus)
            g = G[G.inreg & G.z.notna()]
            out_=[]
            for v in ["z","r20z","ma50d"]:
                gg=g[g[v].notna()]
                sl=stats.linregress(gg[v],gg.ex); out_.append(sl.slope/sl.stderr)
            res.append({"h":h,"off":off,"n":len(g),"t_z":out_[0],"t_r20z":out_[1],"t_ma50d":out_[2]})
    out["slopes_offsets"]=pd.DataFrame(res)
    # 3. graded by r20z buckets in regime, h=5, offset 0
    G = B[(B.i%5==0)&B.f5.notna()].copy()
    mus = G.groupby("coin").f5.mean(); G["ex"]=G.f5-G.coin.map(mus)
    g = G[G.inreg & G.r20z.notna()].copy()
    g["b"]=pd.qcut(g.r20z,4)
    out["r20z_buckets_h5"]=g.groupby("b",observed=True).agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100),raw=("f5",lambda x:x.mean()*100))
    g["bz"]=pd.cut(g.z,[-np.inf,-1,0,1,np.inf])
    out["z_buckets_h5"]=g.groupby("bz",observed=True).agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100),med=("ex",lambda x:x.median()*100))
    out["regime_ex_by_year_h5"]=g.groupby("year").agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100))
    out["regime_ex_by_coin_h5"]=g.groupby("coin").agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100))
    # 4. bars into the regime: early vs late in a regime period
    res=[]
    for c in bars:
        pass
    B["run"]=0
    for (c,w),idx in B.groupby(["coin","w"]).groups.items():
        s=B.loc[idx,"inreg"].values; r=np.zeros(len(s)); k=0
        for j,v in enumerate(s):
            k = k+1 if v else 0; r[j]=k
        B.loc[idx,"run"]=r
    G = B[(B.i%5==0)&B.f5.notna()].copy()
    G["ex"]=G.f5-G.coin.map(mus)
    g=G[G.inreg].copy()
    g["rb"]=pd.cut(g.run,[0,10,30,60,120,1e9])
    out["age_in_regime_h5"]=g.groupby("rb",observed=True).agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100))
    return out
