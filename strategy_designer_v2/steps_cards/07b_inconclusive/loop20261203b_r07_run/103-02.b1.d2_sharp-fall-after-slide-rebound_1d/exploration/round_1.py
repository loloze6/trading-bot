def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allnext = []
        for w, b in wins.items():
            c = b["close"].values
            nxt = np.r_[c[1:]/c[:-1]-1, np.nan]
            allnext.append(nxt[:-1])
        allnext = np.concatenate(allnext)
        mu = np.nanmean(allnext); sd = np.nanstd(allnext)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; o=b["open"].values; h=b["high"].values; l=b["low"].values
            n = len(c)
            r0 = np.r_[np.nan, c[1:]/c[:-1]-1]
            r10p = np.r_[[np.nan]*11, c[10:-1]/c[:-11]-1] if n>11 else np.full(n,np.nan)
            for hz in (1,2,3,5):
                pass
            fwd = {}
            for hz in (1,2,3,5):
                f = np.full(n, np.nan)
                if n>hz: f[:-hz] = c[hz:]/c[:-hz]-1
                fwd[hz]=f
            reg = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            rng = np.where(h-l>0,(c-l)/(h-l),np.nan)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                if not reg.iloc[i] or not (r0[i]<0): continue
                rows.append(dict(coin=coin, w=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                    fc=b["forecast"].iloc[i], r0=r0[i], z=r0[i]/sd, r10p=r10p[i], cl=rng[i],
                    e1=fwd[1][i]-mu, e2=fwd[2][i]-2*mu, e3=fwd[3][i]-3*mu, e5=fwd[5][i]-5*mu,
                    t1=fwd[1][i]))
    d = pd.DataFrame(rows)
    def tday(x, col):
        x = x.dropna(subset=[col])
        g = x.groupby("day")[col].agg(["sum","count"])
        m = x[col].mean(); dev = (x[col]-m).groupby(x["day"]).sum()
        se = np.sqrt((dev**2).sum())/len(x) if len(x)>1 else np.nan
        return pd.Series(dict(n=len(x), days=len(g), mean=m, t=m/se if se>0 else np.nan))
    out = {}
    cases = d[d.fc>0]
    out["cases_all_h"] = pd.DataFrame({h: tday(cases, h) for h in ["e1","e2","e3","e5"]}).T
    out["all_downdays_regime_h"] = pd.DataFrame({h: tday(d, h) for h in ["e1","e2","e3","e5"]}).T
    out["gate_split_e1"] = d.assign(g=(d.r10p<0)).groupby("g").apply(lambda x: tday(x,"e1"))
    out["cases_by_coin"] = cases.groupby("coin").apply(lambda x: tday(x,"e1"))
    out["cases_by_year"] = cases.groupby("year").apply(lambda x: tday(x,"e1"))
    out["cases_by_window"] = cases.groupby("w").apply(lambda x: tday(x,"e1"))
    d["zq"] = pd.qcut(d.z, 5, labels=False, duplicates="drop")
    out["downdays_by_z_quintile_e1"] = d.groupby("zq").apply(lambda x: pd.concat([tday(x,"e1"), pd.Series({"zmean":x.z.mean()})]))
    cases = cases.copy()
    cases["fq"] = pd.qcut(cases.fc.rank(method="first"), 3, labels=False)
    out["cases_by_fc_tercile"] = cases.groupby("fq").apply(lambda x: pd.concat([tday(x,"e1"), pd.Series({"fc":x.fc.mean(),"z":x.z.mean()})]))
    d["clq"] = pd.qcut(d.cl, 3, labels=False, duplicates="drop")
    out["downdays_by_closeloc_e1"] = d.groupby("clq").apply(lambda x: tday(x,"e1"))
    out["corr_z_e1_downdays"] = float(d[["z","e1"]].dropna().corr().iloc[0,1])
    return out
