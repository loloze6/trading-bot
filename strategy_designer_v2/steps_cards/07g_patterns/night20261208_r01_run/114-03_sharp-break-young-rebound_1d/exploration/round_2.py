def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    b0 = next(iter(next(iter(data["bars"].values())).values()))
    out["state_age columns"] = ", ".join([c for c in b0.columns if "state_age" in c or "fall_depth" in c][:6]) or "none"
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(b)
            tr = b["regime_trend"].values
            age = np.full(n, np.nan); cens = np.zeros(n, bool)
            run = 0; started_in = False
            for i in range(n):
                if tr[i] == "falling":
                    if run == 0:
                        started_in = (i > 0 and tr[i-1] != "falling")
                    run += 1
                    age[i] = run; cens[i] = not started_in
                else:
                    run = 0
            for i in range(n):
                r = {"coin": coin, "win": w, "pos": i, "trend": tr[i],
                     "agit": b.at[i, "regime_agitation"], "age": age[i], "cens": cens[i],
                     "alloc": b.at[i, "postRebalance_current_allocation"]}
                for h in (10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                r["p30"] = c[i]/c[i-30]-1 if i >= 30 else np.nan
                r["p10"] = c[i]/c[i-10]-1 if i >= 10 else np.nan
                r["hi30"] = c[i]/c[max(0,i-30):i+1].max()-1 if i >= 30 else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    def summ(s, by, col):
        t = s.groupby(by)[col].agg(["count", "mean", "std"])
        t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
        return t
    for h in (10, 20):
        g = df[df.pos % h == 0].dropna(subset=[f"f{h}"]).copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["x"] = g[f"f{h}"] - g["coin"].map(drift)
        f = g[g.trend == "falling"].copy()
        f["ageq"] = pd.cut(f["age"], [0, 20, 45, 90, 1000])
        out[f"falling: excess f{h} by days in label (uncensored)"] = summ(f[~f.cens], "ageq", "x")
        out[f"falling: excess f{h} by days in label (all)"] = summ(f, "ageq", "x")
        ff = f.dropna(subset=["p10"]).copy()
        ff["young"] = np.where(ff.age <= 45, "young", "old")
        ff["p10s"] = np.where(ff.p10 > 0, "bounce", "drop")
        out[f"falling: excess f{h} by youth x last10 sign"] = summ(ff, ["young", "p10s"], "x")
        if h == 10:
            a = g[g.trend.isin(["falling","choppy","rising"])].dropna(subset=["hi30"]).copy()
            a["hiq"] = pd.qcut(a["hi30"], 4)
            out["all: excess f10 by trend x dist from 30d high"] = summ(a, ["trend", "hiq"], "x")
            ff["rs"] = ff["x"]
            r = stats.spearmanr(ff["age"], ff["x"])
            out["falling f10: spearman age vs excess"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(ff)}"
            r2 = stats.spearmanr(ff["p10"], ff["x"])
            out["falling f10: spearman p10 vs excess"] = f"rho {r2.correlation:.3f} p {r2.pvalue:.3f} n {len(ff)}"
    # book by age bucket (daily)
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            d = d.reset_index(drop=True)
            dd.append(pd.DataFrame({"coin": coin, "br": d["book_return"].values, "cr": d["coin_return"].values}))
    dd = pd.concat(dd)
    out["book daily mean bps / coin mean bps"] = f"{dd.br.mean()*1e4:.2f} / {dd.cr.mean()*1e4:.2f}"
    fl = df[df.trend == "falling"].copy()
    fl["nx"] = df.groupby(["coin","win"])["f10"].transform(lambda s: s)  # placeholder
    return out
