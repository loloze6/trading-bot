def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # ---- book daily returns, drift vs timing, per coin / window / regime
    rows = []
    for coin, ws in data["days"].items():
        cm = []
        for w, d in ws.items():
            cm.append(d["coin_return"].dropna())
        coin_mean = pd.concat(cm).mean() if cm else np.nan
        for w, d in ws.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy()
            dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.set_index("day")
            pos = last["postRebalance_current_allocation"].reindex(dd.index).shift(1)
            tr = last["regime_trend"].reindex(dd.index).shift(1)
            ag = last["regime_agitation"].reindex(dd.index).shift(1)
            yr = dd.index.year
            for i in range(len(dd)):
                rows.append((coin, w, yr[i], dd["book_return"].iloc[i], dd["coin_return"].iloc[i],
                             pos.iloc[i], coin_mean, tr.iloc[i], ag.iloc[i]))
    df = pd.DataFrame(rows, columns=["coin","w","year","br","cr","pos","cmean","trend","agit"]).dropna(subset=["br","pos"])
    df["drift"] = df["pos"]*df["cmean"]
    df["timing"] = df["pos"]*(df["cr"]-df["cmean"])
    df["regime"] = df["trend"].astype(str)+" "+df["agit"].astype(str)
    out["overall bps"] = pd.Series({"book mean": df.br.mean()*1e4, "drift part": df.drift.mean()*1e4,
                                    "timing part": df.timing.mean()*1e4, "coin mean": df.cr.mean()*1e4,
                                    "n coin-days": len(df)})
    def agg(g):
        return pd.Series({"n": len(g), "inpos": (g.pos.abs()>0).mean(), "book_bps": g.br.mean()*1e4,
                          "drift_bps": g.drift.mean()*1e4, "timing_bps": g.timing.mean()*1e4,
                          "sum_book": g.br.sum(), "t_book": g.br.mean()/(g.br.std()/np.sqrt(len(g))) if len(g)>2 else np.nan})
    out["by coin"] = df.groupby("coin").apply(agg)
    out["by window"] = df.groupby("w").apply(agg)
    out["by regime"] = df.groupby("regime").apply(agg)
    out["by year"] = df.groupby("year").apply(agg)
    # ---- cases on grid: forward returns at several horizons, by regime and by scaled rise
    cr = []
    for coin, ws in data["bars"].items():
        allr = {}
        for h in (1,3,5,10,20):
            v = []
            for w, b in ws.items():
                c = b["close"].values
                v += list(c[h::h][:len(c[::h])]/c[::h][:len(c[h::h])]-1)
            allr[h] = np.mean(v) if v else np.nan
        for w, b in ws.items():
            c = b["close"].values
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(20).std()
            z = (r1/sd).values
            r20 = pd.Series(c).pct_change(20).values
            for i in range(0, len(b), 5):
                rec = {"coin": coin, "f": b["forecast"].iloc[i], "z": z[i], "r20": r20[i],
                       "regime": f'{b["regime_trend"].iloc[i]} {b["regime_agitation"].iloc[i]}',
                       "day": str(pd.to_datetime(b["timestamp"].iloc[i]).date())}
                for h in (1,3,5,10,20):
                    rec[f"x{h}"] = c[i+h]/c[i]-1-allr[h] if i+h < len(c) else np.nan
                cr.append(rec)
    C = pd.DataFrame(cr)
    cs = C[C.f > 0]
    def tt(s):
        s = s.dropna(); return pd.Series({"mean%": s.mean()*100, "t": s.mean()/(s.std()/np.sqrt(len(s))), "n": len(s)})
    out["cases fwd excess by horizon"] = pd.DataFrame({h: tt(cs[f"x{h}"]) for h in (1,3,5,10,20)}).T
    out["noncases up r20>0 & z<=0 fwd5"] = tt(C[(C.r20>0)&(C.z<=0)]["x5"])
    out["r20<=0 & z>0 fwd5 (outside)"] = tt(C[(C.r20<=0)&(C.z>0)]["x5"])
    out["cases by regime x5"] = cs.groupby("regime")["x5"].apply(lambda s: tt(s)).unstack()
    cs = cs.copy()
    cs["zq"] = pd.qcut(cs["z"], 3, labels=["low","mid","high"], duplicates="drop")
    out["cases by z tercile"] = cs.groupby("zq")[["x1","x5","x10","x20"]].mean()*100
    C2 = C.dropna(subset=["r20","x5"]).copy()
    C2["r20q"] = pd.qcut(C2["r20"], 5, labels=False)
    out["all grid by r20 quintile x5,x10 %"] = C2.groupby("r20q")[["x5","x10","x20"]].mean()*100
    out["corr r20 vs x10 spearman"] = float(stats.spearmanr(C2.r20, C2.x10, nan_policy="omit")[0])
    return out
