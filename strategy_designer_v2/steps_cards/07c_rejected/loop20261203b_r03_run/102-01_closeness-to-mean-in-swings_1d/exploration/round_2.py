def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    allgrid = []
    colinfo = set()
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            pcols = [c for c in b.columns if "ma_proximity" in c and "last_history" in c]
            for c in b.columns:
                if "debug" in c or "proxim" in c: colinfo.add(c)
            c = b["close"].values.astype(float)
            n = len(b)
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            px = pd.to_numeric(b[pcols[0]], errors="coerce").values if pcols else np.full(n, np.nan)
            fc = pd.to_numeric(b["forecast"], errors="coerce").values
            r1 = pd.Series(c).pct_change().values
            for i in range(0, n, 5):
                rec = {"coin": coin, "w": w, "ra": ra[i], "prox": px[i], "fc": fc[i]}
                for h in (1, 3, 5, 10, 20):
                    rec[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                for h in (5, 20):
                    rec[f"p{h}"] = c[i]/c[i-h]-1 if i-h >= 0 else np.nan
                rec["vol30"] = np.nanstd(r1[max(1,i-29):i+1]) if i >= 10 else np.nan
                rec["year"] = pd.Timestamp(b["timestamp"].iloc[i]).year
                allgrid.append(rec)
    out["debug_cols"] = ", ".join(sorted(colinfo))[:400]
    g = pd.DataFrame(allgrid)
    for h in (1,3,5,10,20):
        g[f"x{h}"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
    r = g[g.ra].copy()
    r["gap"] = np.where(r["prox"] > 0, 1/r["prox"] - 1, np.nan)
    r["key"] = np.where(r["gap"].notna(), -r["gap"], r["fc"])
    out["counts"] = pd.Series({"grid": len(g), "ra": len(r), "ra_prox": int(r["prox"].notna().sum()), "ra_fc_pos": int((r["fc"]>0).sum())})
    out["ra_by_coin"] = r.groupby("coin").agg(n=("f5","count"), f5=("f5","mean"), x5=("x5","mean"), x20=("x20","mean"), gap=("gap","median"))
    rr = r.dropna(subset=["key","f5"]).copy()
    rr["q"] = pd.qcut(rr["key"].rank(method="first"), 4, labels=["far","q2","q3","near"])
    out["by_closeness_q"] = rr.groupby("q").agg(n=("f5","count"), gap=("gap","mean"), fc=("fc","mean"),
        x1=("x1","mean"), x3=("x3","mean"), x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"),
        p5=("p5","mean"), p20=("p20","mean"))
    cors = {}
    for h in (1,3,5,10,20):
        s = rr.dropna(subset=[f"x{h}"])
        rho, p = stats.spearmanr(s["key"], s[f"x{h}"])
        sl = stats.linregress(s["key"], s[f"x{h}"])
        cors[f"closeness_x{h}"] = (round(rho,3), round(sl.slope/sl.stderr,2), len(s))
    r["p5s"] = r["p5"]/(r["vol30"]*np.sqrt(5))
    for pc in ("p5","p20","p5s"):
        for h in (5,10,20):
            s = r.dropna(subset=[pc, f"x{h}"])
            rho, p = stats.spearmanr(s[pc], s[f"x{h}"])
            sl = stats.linregress(s[pc], s[f"x{h}"])
            cors[f"{pc}_x{h}"] = (round(rho,3), round(sl.slope/sl.stderr,2), len(s))
    out["rho_t_n"] = pd.DataFrame(cors, index=["rho","t","n"]).T
    s = r.dropna(subset=["p5s","x5"]).copy()
    s["q"] = pd.qcut(s["p5s"].rank(method="first"), 4, labels=["deepdrop","q2","q3","bigrise"])
    out["by_p5swing_q"] = s.groupby("q").agg(n=("x5","count"), p5s=("p5s","mean"), x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"))
    s20 = r.dropna(subset=["p20","x10"]).copy()
    s20["q"] = pd.qcut(s20["p20"].rank(method="first"), 4, labels=["low","q2","q3","high"])
    out["by_p20_q"] = s20.groupby("q").agg(n=("x10","count"), p20=("p20","mean"), x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"))
    out["ra_by_year"] = r.groupby("year").agg(n=("f5","count"), x5=("x5","mean"), x20=("x20","mean"))
    out["ra_by_window"] = r.groupby("w").agg(n=("f5","count"), x5=("x5","mean"))
    out["ra_vs_all"] = pd.DataFrame({"ra": r[["f5","f10","f20"]].mean(), "all": g[["f5","f10","f20"]].mean()})
    return out
