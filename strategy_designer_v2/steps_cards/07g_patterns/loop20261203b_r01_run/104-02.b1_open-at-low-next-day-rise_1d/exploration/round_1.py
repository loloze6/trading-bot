def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, o, hi, lo = b["close"], b["open"], b["high"], b["low"]
            rng = (hi - lo).replace(0, np.nan)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["ret1"] = c / c.shift(1) - 1
            d["vol20"] = d["ret1"].rolling(20, min_periods=10).std()
            d["zret"] = d["ret1"] / d["vol20"]
            d["openshare"] = (o - lo) / rng
            d["cloc"] = (c - lo) / rng
            d["rngrel"] = (hi - lo) / c / ((hi - lo) / c).rolling(20, min_periods=10).mean()
            d["r5"] = c / c.shift(5) - 1
            d["z5"] = d["r5"] / (d["vol20"] * np.sqrt(5))
            d["r20"] = c / c.shift(20) - 1
            d["z20"] = d["r20"] / (d["vol20"] * np.sqrt(20))
            d["volrel"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["reg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    for h in (1, 3, 5):
        g = D[D["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        D.loc[g.index, f"x{h}"] = g[f"f{h}"] - g["coin"].map(mu)
    R = D[D["reg"]].copy()
    out["n regime bars, days"] = f"{len(R)} bars, {R['day'].nunique()} days"
    out["mean fwd in regime"] = pd.Series({f"x{h}": R[f"x{h}"].mean() for h in (1,3,5)} | {f"t{h}": stats.ttest_1samp(R[f'x{h}'].dropna(),0).statistic for h in (1,3,5)} | {f"n{h}": R[f'x{h}'].notna().sum() for h in (1,3,5)})
    feats = ["openshare","cloc","zret","rngrel","z5","z20","volrel"]
    tab = []
    for f in feats:
        for h in (1,3,5):
            s = R[[f, f"x{h}"]].dropna()
            q = pd.qcut(s[f], 5, labels=False, duplicates="drop")
            m = s.groupby(q)[f"x{h}"].mean()
            rho, p = stats.spearmanr(s[f], s[f"x{h}"])
            sl = stats.linregress(s[f].clip(s[f].quantile(.01), s[f].quantile(.99)), s[f"x{h}"])
            tab.append({"feat": f, "h": h, "n": len(s), "q1": m.iloc[0]*100, "q2": m.iloc[1]*100, "q3": m.iloc[2]*100, "q4": m.iloc[3]*100, "q5": m.iloc[-1]*100, "rho": rho, "t_slope": sl.slope/sl.stderr})
    out["quintiles excess fwd % (regime)"] = pd.DataFrame(tab).round(3)
    up = R[R["ret1"] > 0]; dn = R[R["ret1"] <= 0]
    t2 = []
    for nm, S in (("up", up), ("down", dn)):
        for f in ("openshare", "cloc", "zret"):
            for h in (1,3,5):
                s = S[[f, f"x{h}"]].dropna()
                sl = stats.linregress(s[f], s[f"x{h}"])
                t2.append({"set": nm, "feat": f, "h": h, "n": len(s), "slope": sl.slope*100, "t": sl.slope/sl.stderr, "mean": s[f"x{h}"].mean()*100})
    out["up vs down slopes"] = pd.DataFrame(t2).round(3)
    wd = R.groupby("wd")["x1"].agg(["mean","count","std"]); wd["t"] = wd["mean"]/(wd["std"]/np.sqrt(wd["count"]))
    out["weekday x1 (regime)"] = (wd.assign(mean=wd["mean"]*100)).round(3)
    yr = R.assign(yr=R["day"].dt.year).groupby("yr")[["x1","x3"]].agg(["mean","count"])
    out["by year"] = yr.round(4)
    # book: largest gains/losses
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bk.append(dd.assign(coin=coin, win=w))
    B = pd.concat(bk)
    br = B.groupby("day")["book_return"].mean().dropna()
    out["book daily mean bps, std, n"] = f"{br.mean()*1e4:.2f}, {br.std()*1e4:.1f}, {len(br)}"
    return out
