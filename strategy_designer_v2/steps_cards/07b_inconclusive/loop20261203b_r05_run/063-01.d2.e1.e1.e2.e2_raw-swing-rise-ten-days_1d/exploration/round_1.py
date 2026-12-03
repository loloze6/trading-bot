import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1,3,5,10,15,20]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c)-h, h)
                rs += list(c[idx+h]/c[idx]-1)
            drift[(coin,h)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = pd.Series(c).pct_change()
            sw = r / r.rolling(30).std()
            year = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b)
            for i in range(0, n, 10):
                # first case in grid cell: rising calm, raw swing-scaled rise >0
                for j in range(i, min(i+10, n)):
                    if b.loc[j,"regime_trend"]=="rising" and b.loc[j,"regime_agitation"]=="calm" and sw.iloc[j]>0 and b.loc[j,"forecast"]>0:
                        d = {"coin":coin,"window":w,"year":year.iloc[j],"sw":sw.iloc[j],"fc":b.loc[j,"forecast"],"dayk":str(b.loc[j,"timestamp"])[:10]}
                        for h in H:
                            if j+h < n:
                                d[f"u{h}"] = c[j+h]/c[j]-1 - drift[(coin,h)]
                                d[f"t{h}"] = c[j+h]/c[j]-1
                        rows.append(d); break
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        res = {"n": len(g)}
        for h in H:
            x = g[f"u{h}"].dropna()
            res[f"mean_u{h}"] = x.mean()
            res[f"t_u{h}"] = x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
        x = g[["sw","u10"]].dropna()
        if len(x)>3:
            s = stats.linregress(x["sw"], x["u10"]); res["slope10_sw"]=s.slope; res["tslope10"]=s.slope/s.stderr
        return pd.Series(res)
    out["all"] = summ(df)
    out["by_coin"] = df.groupby("coin").apply(summ)
    out["by_year"] = df.groupby("year").apply(summ)
    df["swq"] = pd.qcut(df["sw"], 5, labels=False)
    out["by_sw_quintile"] = df.groupby("swq").apply(summ)
    out["sw_quint_bounds"] = df.groupby("swq")["sw"].agg(["min","max","mean"])
    df["fcq"] = pd.qcut(df["fc"], 5, labels=False, duplicates="drop")
    out["by_fc_quintile"] = df.groupby("fcq").apply(summ)
    return out
