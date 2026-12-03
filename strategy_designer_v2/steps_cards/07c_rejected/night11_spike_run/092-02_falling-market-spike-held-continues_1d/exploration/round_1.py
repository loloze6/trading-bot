def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            r = c.pct_change()
            allret.append(pd.DataFrame({"coin": coin, "r": r}))
            sd = r.rolling(20, min_periods=15).std().shift(1)
            z = r / sd
            tr60 = c / c.shift(60) - 1
            vol30 = r.rolling(30, min_periods=20).std()
            volrank = vol30.rolling(365, min_periods=60).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            n = len(c)
            for s in range(61, n):
                if not (z[s] >= 2):
                    continue
                d = dict(coin=coin, win=w, z=z[s], r0=r[s], tr=tr60[s], vr=volrank[s], sd=sd[s])
                for h in (1, 2, 3, 5, 10):
                    d[f"f{h}"] = c[s + h] / c[s] - 1 if s + h < n else np.nan
                d["r1"] = r[s + 1] if s + 1 < n else np.nan
                d["r2"] = r[s + 2] if s + 2 < n else np.nan
                d["d2_5"] = c[s + 5] / c[s + 1] - 1 if s + 5 < n else np.nan
                rows.append(d)
    ev = pd.DataFrame(rows)
    ar = pd.concat(allret)
    drift = ar.groupby("coin")["r"].mean()
    ev["dr"] = ev["coin"].map(drift)
    ev["prof"] = np.where(ev["tr"] < -0.1, "falling", np.where(ev["tr"] > 0.1, "rising", "choppy"))
    ev["agit"] = np.where(ev["vr"] > 0.5, "agit", "calm")
    def summ(g):
        out = {"n": len(g)}
        for col, h in (("r1", 1), ("r2", 1), ("f2", 2), ("f3", 3), ("f5", 5), ("f10", 10), ("d2_5", 4)):
            x = (g[col] - h * g["dr"]).dropna()
            out[col + "_mean"] = x.mean()
            out[col + "_t"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series(out)
    res = {}
    res["by_profile"] = ev.groupby("prof").apply(summ)
    ev["prof2"] = ev["prof"] + "_" + ev["agit"]
    res["by_profile_agit"] = ev.groupby("prof2").apply(summ)
    fal = ev[ev.prof == "falling"].copy()
    fal["zq"] = pd.qcut(fal["z"], 3, labels=["z_lo", "z_mid", "z_hi"])
    res["falling_by_z"] = fal.groupby("zq").apply(summ)
    fal["held"] = np.where(fal["r1"] > 0, "day1_up", "day1_down")
    res["falling_by_day1"] = fal.groupby("held").apply(summ)
    allz = ev.copy()
    allz["zq"] = pd.qcut(allz["z"], 3, labels=["z_lo", "z_mid", "z_hi"])
    res["all_by_z"] = allz.groupby("zq").apply(summ)
    fal["yr"] = fal["win"]
    res["falling_by_window"] = fal.groupby("win").apply(lambda g: pd.Series({"n": len(g), "r2_ex": (g.r2 - g.dr).mean(), "f5_ex": (g.f5 - 5 * g.dr).mean()}))
    res["falling_by_coin"] = fal.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "r1_ex": (g.r1 - g.dr).mean(), "r2_ex": (g.r2 - g.dr).mean(), "f5_ex": (g.f5 - 5 * g.dr).mean()}))
    cs = {}
    for col in ("r1", "r2", "f5", "f10"):
        x = fal[["z", col]].dropna()
        cs[col] = stats.spearmanr(x["z"], x[col])[0]
    res["falling_spearman_z"] = pd.Series(cs)
    return res
