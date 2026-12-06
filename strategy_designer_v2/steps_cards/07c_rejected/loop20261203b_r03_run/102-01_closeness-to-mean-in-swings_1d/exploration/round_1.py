def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats

    def parse(v):
        if isinstance(v, dict): return v
        if isinstance(v, str):
            for f in (json.loads, ast.literal_eval):
                try: return f(v)
                except Exception: pass
        return None

    def prox(v):
        d = parse(v)
        if not d: return np.nan
        c = d.get("ma_proximity", d)
        if isinstance(c, dict):
            x = c.get("last_history_value", np.nan)
            try: return float(x)
            except Exception: return np.nan
        return np.nan

    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            px = b["debug_info.components"].apply(prox).values
            r1 = pd.Series(c).pct_change().values
            for i in range(0, n, 5):
                rec = {"coin": coin, "w": w, "i": i, "ra": ra[i], "prox": px[i],
                       "fc": b["forecast"].iloc[i]}
                for h in (1, 3, 5, 10, 20):
                    rec[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                for h in (5, 10, 20):
                    rec[f"p{h}"] = c[i]/c[i-h]-1 if i-h >= 0 else np.nan
                rec["vol30"] = np.nanstd(r1[max(1,i-29):i+1]) if i >= 10 else np.nan
                rec["year"] = pd.Timestamp(b["timestamp"].iloc[i]).year
                allgrid.append(rec)
    g = pd.DataFrame(allgrid)
    for h in (1,3,5,10,20):
        g[f"x{h}"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
    r = g[g.ra].copy()
    r["gap"] = 1/r["prox"] - 1
    out = {}
    out["counts"] = pd.Series({"grid": len(g), "ra": len(r), "ra_prox": r["prox"].notna().sum()})
    out["ra_by_coin"] = r.groupby("coin").agg(n=("f5","count"), f5=("f5","mean"), x5=("x5","mean"), gap=("gap","median"))
    rr = r.dropna(subset=["gap","f5"]).copy()
    rr["q"] = pd.qcut(rr["gap"].rank(method="first"), 4, labels=["near","q2","q3","far"])
    out["by_gap_q"] = rr.groupby("q").agg(n=("f5","count"), gap=("gap","mean"),
        x1=("x1","mean"), x3=("x3","mean"), x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"),
        p5=("p5","mean"), p20=("p20","mean"))
    cors = {}
    for h in (1,3,5,10,20):
        s = rr.dropna(subset=[f"x{h}"])
        rho, p = stats.spearmanr(-s["gap"], s[f"x{h}"])
        cors[f"closeness_vs_x{h}"] = (round(rho,3), len(s))
    for pc in ("p5","p20"):
        for h in (5,10,20):
            s = r.dropna(subset=[pc, f"x{h}"])
            rho, p = stats.spearmanr(s[pc], s[f"x{h}"])
            cors[f"{pc}_vs_x{h}"] = (round(rho,3), len(s))
    out["spearman"] = pd.DataFrame(cors, index=["rho","n"]).T
    # pullback depth graded (p5 in swings)
    r["p5s"] = r["p5"]/(r["vol30"]*np.sqrt(5))
    s = r.dropna(subset=["p5s","x5"]).copy()
    s["q"] = pd.qcut(s["p5s"].rank(method="first"), 4, labels=["deepdrop","q2","q3","bigrise"])
    out["by_p5swing_q"] = s.groupby("q").agg(n=("x5","count"), p5s=("p5s","mean"), x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"))
    s20 = r.dropna(subset=["p20","x10"]).copy()
    s20["q"] = pd.qcut(s20["p20"].rank(method="first"), 4, labels=["low","q2","q3","high"])
    out["by_p20_q"] = s20.groupby("q").agg(n=("x10","count"), p20=("p20","mean"), x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"))
    out["ra_by_year"] = r.groupby("year").agg(n=("f5","count"), x5=("x5","mean"), x20=("x20","mean"))
    out["ra_vs_all_mean"] = pd.DataFrame({"ra": r[["f5","f10","f20"]].mean(), "all": g[["f5","f10","f20"]].mean()})
    return out
