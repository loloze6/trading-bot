def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3,5,10,15,20]
    rows = []
    coin_mean = {}
    for coin, wins in bars.items():
        # normal drift per horizon: non-overlapping grid over all windows
        for h in H:
            vals = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c)-h, h)
                vals += list(c[idx+h]/c[idx]-1)
            coin_mean[(coin,h)] = np.mean(vals) if vals else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(20).std()
            slide = (pd.Series(c)/pd.Series(c).shift(2)-1)/sd
            fall = r1.shift(2)/sd.shift(2)
            for i in range(len(df)):
                reg = df.loc[i,"regime"]
                if reg != "mean_reversion":
                    continue
                d = {"coin":coin,"win":w,"day":str(df.loc[i,"timestamp"])[:10],
                     "year":str(df.loc[i,"timestamp"])[:4],
                     "fc":df.loc[i,"forecast"],"slide":slide.iloc[i],"fall":fall.iloc[i],
                     "trend":df.loc[i,"regime_trend"],"agit":df.loc[i,"regime_agitation"]}
                for h in H:
                    if i+h < len(c):
                        d[f"ex{h}"] = -(c[i+h]/c[i]-1 - coin_mean[(coin,h)])
                        d[f"tot{h}"] = -(c[i+h]/c[i]-1)
                    else:
                        d[f"ex{h}"] = np.nan; d[f"tot{h}"]=np.nan
                rows.append(d)
    t = pd.DataFrame(rows)
    t["case"] = t["fc"] < 0
    def tday(s, days):
        g = pd.DataFrame({"v":s.values - s.mean(),"d":days.values}).dropna().groupby("d")["v"].sum()
        n = len(g)
        se = np.sqrt((g**2).sum())/n if n>1 else np.nan
        return s.mean()/se if se and se>0 else np.nan
    out = {}
    # case vs rebounded, by horizon
    hr = []
    for grp, sub in t.groupby("case"):
        for h in H:
            s = sub[f"ex{h}"].dropna(); dd = sub.loc[s.index,"day"]
            hr.append({"case":grp,"h":h,"n":len(s),"days":dd.nunique(),"mean_ex":s.mean(),
                       "t_day":tday(s,dd),"mean_tot":sub[f"tot{h}"].mean(),"hit":(s>0).mean()})
    out["by_group_horizon"] = pd.DataFrame(hr)
    c = t[t.case].copy()
    def summ(g):
        s = g["ex10"].dropna()
        return pd.Series({"n":len(s),"days":g.loc[s.index,"day"].nunique(),"mean_ex10":s.mean(),
                          "t":tday(s,g.loc[s.index,"day"]),"hit":(s>0).mean(),"mean_ex20":g["ex20"].mean()})
    out["cases_by_coin"] = c.groupby("coin").apply(summ)
    out["cases_by_trend"] = c.groupby("trend").apply(summ)
    out["cases_by_year"] = c.groupby("year").apply(summ)
    c["sq"] = pd.qcut(c["slide"], 3, labels=["deep","mid","shallow"])
    out["cases_by_slide_tercile"] = c.groupby("sq").apply(summ)
    c["fq"] = pd.qcut(c["fall"], 2, labels=["sharper","milder"])
    out["cases_by_fall_half"] = c.groupby("fq").apply(summ)
    tt = t.copy(); tt["trend"]=tt["trend"]
    out["rebound_by_trend"] = t[~t.case].groupby("trend").apply(summ)
    out["spearman_slide_ex10_cases"] = float(stats.spearmanr(-c["slide"], c["ex10"], nan_policy="omit")[0])
    out["spearman_slide_ex10_all"] = float(stats.spearmanr(-t["slide"], t["ex10"], nan_policy="omit")[0])
    return out
