def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            vr = v / v.shift(1).rolling(30).mean()
            b["lvr"] = np.log(vr); b["up"] = r1 > 0; b["r1"] = r1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin", "win", "pos", "rc", "lvr", "up", "r1", "f1", "f2", "f3", "f5", "day", "timestamp"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    res = []; coinres = []; winres = []
    for h in (1, 2, 3, 5):
        g = df[df["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        sd = g.groupby("coin")[f"f{h}"].std()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        g["str"] = g["ex"] / g["coin"].map(sd)
        u = g[g["rc"] & g["up"]].dropna(subset=["ex", "lvr"])
        thin = u[u["lvr"] < 0]; heavy = u[u["lvr"] >= 0]
        def dt(x):
            s = x.groupby("day")["ex"].sum(); n = x.groupby("day").size().sum()
            m = x["ex"].sum() / n
            dev = (x["ex"] - m).groupby(x["day"]).sum()
            k = len(dev); se = np.sqrt((dev**2).sum() * k / (k - 1)) / n
            return m, m / se, k
        mt, tt, kt = dt(thin)
        res.append({"h": h, "grp": "thin(<avg)", "n": len(thin), "days": kt, "mean_ex%": mt*100, "t_day": tt,
                    "strength": thin["str"].mean(), "total%": thin[f"f{h}"].mean()*100})
        mh, th, kh = dt(heavy)
        res.append({"h": h, "grp": "heavy(>=avg)", "n": len(heavy), "days": kh, "mean_ex%": mh*100, "t_day": th,
                    "strength": heavy["str"].mean(), "total%": heavy[f"f{h}"].mean()*100})
        res.append({"h": h, "grp": "thin-heavy welch", "n": len(u), "days": np.nan,
                    "mean_ex%": (thin["ex"].mean()-heavy["ex"].mean())*100,
                    "t_day": stats.ttest_ind(thin["ex"], heavy["ex"], equal_var=False).statistic,
                    "strength": np.nan, "total%": np.nan})
        q = pd.qcut(u["lvr"], 5, labels=False)
        for k, gg in u.groupby(q):
            res.append({"h": h, "grp": f"q{k}", "n": len(gg), "days": np.nan, "mean_ex%": gg["ex"].mean()*100,
                        "t_day": stats.ttest_1samp(gg["ex"], 0).statistic, "strength": gg["str"].mean(), "total%": gg[f"f{h}"].mean()*100})
        rho = stats.spearmanr(u["lvr"], u["ex"])
        res.append({"h": h, "grp": "rho(lvr,ex)", "n": len(u), "days": np.nan, "mean_ex%": rho.correlation, "t_day": rho.pvalue,
                    "strength": np.nan, "total%": np.nan})
        if h == 1:
            for cn, gg in thin.groupby("coin"):
                coinres.append({"coin": cn, "n": len(gg), "mean_ex%": gg["ex"].mean()*100,
                                "heavy_mean%": heavy[heavy.coin == cn]["ex"].mean()*100})
            thin = thin.copy(); thin["yr"] = pd.to_datetime(thin["timestamp"]).dt.year
            for yr, gg in thin.groupby("yr"):
                winres.append({"year": yr, "n": len(gg), "mean_ex%": gg["ex"].mean()*100,
                               "t": stats.ttest_1samp(gg["ex"], 0).statistic if len(gg) > 2 else np.nan})
            # same-day size control: thin up days by r1 tercile
            thin["sz"] = pd.qcut(thin["r1"], 3, labels=["small", "mid", "big"])
            out["h1_thin_by_upday_size"] = thin.groupby("sz")["ex"].agg(["count", "mean"])
    out["by_group"] = pd.DataFrame(res)
    out["h1_thin_by_coin"] = pd.DataFrame(coinres)
    out["h1_thin_by_year"] = pd.DataFrame(winres)
    return out
