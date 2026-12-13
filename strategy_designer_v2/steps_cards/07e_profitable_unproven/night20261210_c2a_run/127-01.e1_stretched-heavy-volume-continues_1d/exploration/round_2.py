def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]; days = data["days"]
    def ct(x):
        if len(x) < 3: return np.nan
        dsum = x.groupby("day")["ex"].apply(lambda s: (s - x.ex.mean()).sum())
        G = len(dsum); se = np.sqrt((dsum**2).sum() * G/(G-1)) / len(x)
        return x.ex.mean()/se if se > 0 else np.nan
    def summ(x):
        return pd.Series({"n": len(x), "days": x.day.nunique(), "ex_pct": x.ex.mean()*100,
                          "med_pct": x.ex.median()*100, "win": (x.ex > 0).mean(), "t": ct(x)})
    for h in [3, 5]:
        cs = []
        for c in bars:
            allg = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(b) - h, h)
                allg.append(cl[idx + h] / cl[idx] - 1)
            mu = np.concatenate(allg).mean()
            for w, b in bars[c].items():
                b = b.reset_index(drop=True)
                cl = b["close"]; r = cl.pct_change()
                st = (cl / cl.rolling(20).mean() - 1) / r.rolling(20).std()
                vr = b["volume"] / b["volume"].shift(1).rolling(30).mean()
                ret20 = cl / cl.shift(20) - 1
                fwd = cl.shift(-h) / cl - 1
                for i in range(0, len(b) - h, h):
                    if b.loc[i, "regime_trend"] != "rising" or pd.isna(st[i]) or pd.isna(vr[i]):
                        continue
                    cs.append((c, w, b.loc[i, "timestamp"], st[i], vr[i], b.loc[i, "regime_agitation"], fwd[i] - mu, ret20[i]))
        C = pd.DataFrame(cs, columns=["coin","win","ts","st","vr","agit","ex","r20"])
        C["day"] = pd.to_datetime(C.ts).dt.floor("D"); C["year"] = C.day.dt.year
        C["sbin"] = pd.cut(C.st, [-np.inf, 0, 1, 2, 3, 4, np.inf])
        C["vbin"] = pd.cut(C.vr, [0, 0.8, 1.2, 2, np.inf])
        out[f"h{h}_grid_ex_pct"] = C.pivot_table(index="sbin", columns="vbin", values="ex", aggfunc="mean", observed=True) * 100
        out[f"h{h}_grid_n"] = C.pivot_table(index="sbin", columns="vbin", values="ex", aggfunc="size", observed=True)
        S = C[C.st >= 2]
        out[f"h{h}_st2_by_year"] = S.groupby("year").apply(summ)
        out[f"h{h}_st2_noDOGE_no2017_2021"] = summ(S[(S.coin != "DOGEUSD") & (~S.year.isin([2017, 2021]))])
        out[f"h{h}_st2_noDOGE"] = summ(S[S.coin != "DOGEUSD"])
        out[f"h{h}_st2_vr_ge1"] = summ(S[S.vr >= 1])
        out[f"h{h}_st2_vr_lt1"] = summ(S[S.vr < 1])
        out[f"h{h}_st3_all_vol"] = summ(C[C.st >= 3])
        out[f"h{h}_st3_by_agit"] = C[C.st >= 3].groupby("agit").apply(summ)
        # early burst (brief): heavy volume, low stretch
        out[f"h{h}_early_burst_st_lt1_vr_ge1.5"] = summ(C[(C.st < 1) & (C.vr >= 1.5)])
        # 20-day return graded
        C["rbin"] = pd.qcut(C.r20, 5)
        out[f"h{h}_by_ret20_quintile"] = C.groupby("rbin", observed=True).apply(summ)
    # book concentration by day
    rows = []
    for c in days:
        for w, d in days[c].items():
            rows.append(d.assign(coin=c))
    D = pd.concat(rows).dropna(subset=["book_return"])
    dm = D.groupby("day")["book_return"].mean().sort_values(ascending=False)
    out["book_day_concentration"] = pd.Series({"days": len(dm), "sum": dm.sum(), "top10_days": dm.head(10).sum(),
                                               "top30_days": dm.head(30).sum(), "worst10": dm.tail(10).sum()})
    return out
