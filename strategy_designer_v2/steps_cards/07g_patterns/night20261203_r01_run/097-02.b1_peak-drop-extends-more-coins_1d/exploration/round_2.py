def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l) / c
            for H in (2, 3, 5, 7):
                b[f"f{H}"] = c.shift(-H) / c - 1
            b["mr20"] = rng.rolling(20).mean()
            for k in (2, 3, 5):
                b[f"r{k}n"] = (c / c.shift(k) - 1) / b["mr20"]
            b["dd5n"] = (c / c.rolling(5).max() - 1) / b["mr20"]
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    isra = (df.regime_trend == "rising") & (df.regime_agitation == "agitated")
    out = {}
    summ = {}
    bycoin = {}
    byyear = {}
    for H in (2, 3, 5, 7):
        g_all = df[df.pos % H == 0].dropna(subset=[f"f{H}"])
        drift = g_all.groupby("coin")[f"f{H}"].mean()
        usual = g_all.groupby("coin")[f"f{H}"].std()
        g = df[isra & (df.pos % H == 0)].dropna(subset=[f"f{H}"]).copy()
        g["ex"] = (g[f"f{H}"] - g.coin.map(drift))
        for feat in ["r2n", "r3n", "r5n", "dd5n"]:
            gg = g.dropna(subset=[feat])
            s = stats.linregress(gg[feat], gg["ex"])
            neg = gg[gg[feat] < 0]
            sn = stats.linregress(neg[feat], neg["ex"]) if len(neg) > 10 else None
            q = pd.qcut(gg[feat].rank(method="first"), 3, labels=False)
            low = gg[q == 0]
            # day-clustered t of short-side unusual move in bottom tercile
            dsum = (-low["ex"]).groupby(low["day"]).sum()
            tday = dsum.mean() / (dsum.std() / np.sqrt(len(dsum))) * 1.0
            # day-clustered slope via residual approach: sum per day of x*e
            x = gg[feat] - gg[feat].mean(); e = gg["ex"] - gg["ex"].mean()
            b1 = (x * e).sum() / (x ** 2).sum()
            res = e - b1 * x
            sc = (x * res).groupby(gg["day"]).sum()
            se_cl = np.sqrt((sc ** 2).sum()) / (x ** 2).sum()
            summ[(H, feat)] = dict(n=len(gg), slope_t=s.slope / s.stderr, slope_t_daycl=b1 / se_cl,
                                   n_neg=len(neg), slope_t_neg_only=(sn.slope / sn.stderr) if sn else np.nan,
                                   low_short_unusual=-low["ex"].mean(), low_t_daycl=tday, low_days=len(dsum),
                                   low_strength=(-low["ex"] / low.coin.map(usual)).mean())
            if feat == "r3n" and H in (3, 5):
                for coin, cg in gg.groupby("coin"):
                    if len(cg) > 15:
                        ss = stats.linregress(cg[feat], cg["ex"])
                        bycoin[(H, coin)] = dict(n=len(cg), slope_t=ss.slope / ss.stderr)
                for y, cg in gg.groupby("year"):
                    if len(cg) > 15:
                        ss = stats.linregress(cg[feat], cg["ex"])
                        byyear[(H, y)] = dict(n=len(cg), slope_t=ss.slope / ss.stderr)
    out["slopes and short tercile (rising agitated)"] = pd.DataFrame(summ).T.round(4)
    out["r3n slope by coin"] = pd.DataFrame(bycoin).T.round(3)
    out["r3n slope by year"] = pd.DataFrame(byyear).T.round(3)
    # same in other regimes for comparison (H=3, r3n)
    comp = {}
    g_all = df[df.pos % 3 == 0].dropna(subset=["f3"])
    drift = g_all.groupby("coin")["f3"].mean()
    for (t, a), gg in df[df.pos % 3 == 0].dropna(subset=["f3", "r3n"]).groupby(["regime_trend", "regime_agitation"]):
        if len(gg) > 40:
            ex = gg["f3"] - gg.coin.map(drift)
            s = stats.linregress(gg["r3n"], ex)
            comp[f"{t} {a}"] = dict(n=len(gg), slope_t=s.slope / s.stderr)
    out["r3n -> 3d excess, by regime"] = pd.DataFrame(comp).T.round(3)
    return out
