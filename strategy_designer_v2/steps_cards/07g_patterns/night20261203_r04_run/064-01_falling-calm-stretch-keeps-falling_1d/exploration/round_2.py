def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    for H in (5, 10):
        drift = {}
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drift[coin] = np.mean(allr) if allr else np.nan
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"]; r = c.pct_change(); sd = r.rolling(20).std()
                fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
                age = fc.groupby((~fc).cumsum()).cumsum()
                f = pd.DataFrame({
                    "age": age,
                    "ret5z": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                    "ret10z": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                    "ret1z": r / sd,
                    "fwd": c.shift(-H) / c - 1 - drift[coin],
                    "fc": fc, "coin": coin, "win": w,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                })
                rows.append(f.iloc[list(range(0, len(f), H))])
        d = pd.concat(rows)
        d = d[d["fc"] & d["fwd"].notna()].copy()
        d["short"] = -d["fwd"]
        res = []
        for ft in ["age", "ret5z", "ret10z", "ret1z"]:
            x = d[[ft, "short", "win", "coin", "day"]].dropna()
            sl = stats.linregress(x[ft], x["short"])
            # day-clustered t of slope
            xc = x[ft] - x[ft].mean(); e = x["short"] - (sl.intercept + sl.slope * x[ft])
            s = (xc * e).groupby(x["day"]).sum()
            se_cl = np.sqrt((s ** 2).sum()) / (xc ** 2).sum()
            # by-window sign of slope (windows with >=8 cases)
            signs = []
            for w, g in x.groupby("win"):
                if len(g) >= 8 and g[ft].std() > 0:
                    signs.append(np.sign(stats.linregress(g[ft], g["short"]).slope))
            cs = []
            for cn, g in x.groupby("coin"):
                if len(g) >= 10 and g[ft].std() > 0:
                    cs.append(np.sign(stats.linregress(g[ft], g["short"]).slope))
            q = pd.qcut(x[ft].rank(method="first"), 3, labels=False)
            qm = x.groupby(q)["short"].mean()
            res.append({"feat": ft, "n": len(x), "days": x["day"].nunique(), "t": sl.slope / sl.stderr,
                        "t_daycl": sl.slope / se_cl, "win_pos": sum(1 for v in signs if v > 0), "win_n": len(signs),
                        "coin_pos": sum(1 for v in cs if v > 0), "coin_n": len(cs),
                        "t1": qm.iloc[0], "t2": qm.iloc[1], "t3": qm.iloc[2]})
        out[f"H{H} features"] = pd.DataFrame(res).round(4)
    # book: daily returns in regime, by position sign and around largest days
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            age = fc.groupby((~fc).cumsum()).cumsum()
            pos = b["postRebalance_current_allocation"]
            nxt = b["close"].shift(-1) / b["close"] - 1
            dd.append(pd.DataFrame({"g": pos * nxt, "fc": fc, "age": age, "held": pos != 0}))
    dd = pd.concat(dd)
    dd = dd[dd["fc"] & dd["g"].notna()]
    dd["ageb"] = pd.cut(dd["age"], [0, 20, 40, 80, 1000])
    out["book gain by regime age"] = dd.groupby("ageb", observed=True)["g"].agg(["count", "mean"]).round(5)
    return out
