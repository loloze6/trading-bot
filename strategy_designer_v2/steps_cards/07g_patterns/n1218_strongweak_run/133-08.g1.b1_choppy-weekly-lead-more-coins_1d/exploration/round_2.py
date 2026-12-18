import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    recs = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = np.log(df["close"].astype(float).values)
            cols = [f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in df]
            oc = np.log(df[cols].astype(float).values)
            n = len(df)
            tr = df["regime_trend"].values; ag = df["regime_agitation"].values
            r1 = np.r_[np.nan, np.diff(c)]
            vol = pd.Series(r1).rolling(30, min_periods=20).std().values
            ts = pd.to_datetime(df["timestamp"])
            # days since trend state became choppy
            age = np.zeros(n); a = 0
            for i in range(n):
                a = a + 1 if (i > 0 and tr[i] == tr[i-1]) else 0
                age[i] = a
            H = 7
            for t in range(0, n - H, H):
                fo = c[t+H] - c[t]; fon = oc[t+H] - oc[t]
                if not np.isfinite(fon).any(): continue
                fr = fo - np.nanmean(fon)
                for L in [3, 7, 14]:
                    if t - L < 0: continue
                    go = oc[t] - oc[t-L]
                    if not np.isfinite(go).any(): continue
                    gap = (c[t]-c[t-L]) - np.nanmean(go)
                    recs.append((coin, w, L, str(ts[t].date()), ts[t].year, tr[t], ag[t], age[t],
                                 gap, gap/(vol[t]*np.sqrt(L)) if vol[t] > 0 else np.nan, fr, fo, np.nanmean(fon)))
    d = pd.DataFrame(recs, columns=["coin","w","L","day","yr","trend","agit","age","gap","gz","fr","fo","fm"]).dropna()
    d["v"] = -d["gz"].clip(-4,4)*d["fr"]
    def tday(sub, col="v"):
        s = sub.groupby("day")[col].sum()
        if len(s) < 5: return pd.Series({"cases":len(sub),"days":len(s),"mean":np.nan,"t":np.nan})
        return pd.Series({"cases":len(sub),"days":len(s),"mean":s.mean(),"t":s.mean()/(s.std(ddof=1)/np.sqrt(len(s)))})
    ch = d[d.trend=="choppy"]
    out = {}
    out["choppy_by_L_side"] = ch.assign(side=np.where(ch.gz<0,"laggard_long","leader_short")).groupby(["L","side"]).apply(tday)
    ch7 = ch[ch.L==7]
    out["choppy_L7_by_coin"] = ch7.groupby("coin").apply(tday)
    out["choppy_L7_by_year"] = ch7.groupby("yr").apply(tday)
    ch7 = ch7.assign(ageb=pd.cut(ch7.age, [-1,5,10,20,1000]))
    out["choppy_L7_by_age"] = ch7.groupby("ageb").apply(tday)
    out["choppy_L7_by_window_third"] = ch7.assign(wn=ch7.w.str[1:].astype(int)).assign(
        part=lambda x: pd.cut(x.wn,[0,6,12,18])).groupby("part").apply(tday)
    # leader absolute: laggard own forward vs market forward split
    ch7q = ch7.assign(q=pd.qcut(ch7.gz,5,labels=False))
    out["choppy_L7_q_own_mkt_rel_pct"] = ch7q.groupby("q")[["fo","fm","fr"]].mean()*100
    # graded? spearman gz vs fr in choppy by L
    out["choppy_spearman"] = pd.DataFrame([(L, *stats.spearmanr(s.gz, s.fr)) for L, s in ch.groupby("L")], columns=["L","rho","p"])
    return out
