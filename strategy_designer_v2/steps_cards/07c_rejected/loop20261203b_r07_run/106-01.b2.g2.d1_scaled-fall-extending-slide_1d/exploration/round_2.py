def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            sd20l = r1.shift(1).rolling(20).std()
            hi = b["high"].astype(float).rolling(10).max(); lo = b["low"].astype(float).rolling(10).min()
            pos10 = (c - lo) / (hi - lo)
            prior10 = c.shift(1) / c.shift(11) - 1
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"].astype(float)
            n = len(b)
            for h in (1, 2):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(n) % h) == 0
                df = pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd, "r1": r1,
                                   "z": -r1 / sd20, "zl": -r1 / sd20l, "pos10": pos10, "fc": fc,
                                   "prior10": prior10, "reg": reg, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                                   "year": pd.to_datetime(b["timestamp"]).dt.year})
                rows.append(df[grid])
    d = pd.concat(rows).dropna(subset=["fwd"])
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    rg = d[d.reg]
    out = {}
    tab = []
    def fit(sub, x, name, h):
        sub = sub.dropna(subset=[x, "ex"])
        if len(sub) < 20: return
        res = stats.linregress(sub[x], sub["ex"])
        rho, p = stats.spearmanr(sub[x], sub["ex"])
        lo_, hi_ = sub["ex"].quantile([0.05, 0.95])
        exw = sub["ex"].clip(lo_, hi_)
        rw = stats.linregress(sub[x], exw)
        # by-day cluster t of mean ex
        dm = sub.groupby("day")["ex"].sum()
        tday = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 2 else np.nan
        tab.append({"h": h, "test": name, "n": len(sub), "t_slope": res.slope / res.stderr,
                    "spearman": rho, "p_sp": p, "t_slope_winsor": rw.slope / rw.stderr,
                    "mean_ex_%": sub["ex"].mean() * 100, "t_mean_byday": tday})
    for h in (1, 2):
        s = rg[rg.h == h]
        down = s[s.r1 < 0]; slide = down[down.prior10 < 0]; noslide = down[down.prior10 >= 0]
        fit(down, "z", "down_z", h); fit(slide, "z", "slide_z", h); fit(noslide, "z", "noslide_z", h)
        fit(slide, "zl", "slide_zlag", h)
        fit(slide[slide.fc > 0], "fc", "slide_forecast", h)
        fit(slide[slide.fc > 0], "z", "slide_z_fcpos", h)
        fit(down, "pos10", "down_pos10", h)
        fit(s, "r1", "all_r1", h)
        up = s[s.r1 > 0]
        fit(up, "z", "up_z(neg rise)", h)
    out["fits"] = pd.DataFrame(tab)
    s = rg[(rg.h == 2) & (rg.r1 < 0)].dropna(subset=["z"]).copy()
    s["qb"] = pd.qcut(s["z"], 4, labels=False)
    g = s.groupby("qb").agg(n=("ex", "size"), z_mean=("z", "mean"), ex_mean=("ex", "mean"), ex_med=("ex", "median"), std=("ex", "std"))
    g["t"] = g["ex_mean"] / (g["std"] / np.sqrt(g["n"]))
    out["h2_down_z_quartiles"] = g
    sl = rg[(rg.h == 2) & (rg.r1 < 0) & (rg.prior10 < 0)]
    out["corr_fc_z_slide"] = float(sl[sl.fc > 0][["fc", "z"]].corr().iloc[0, 1]) if (sl.fc > 0).sum() > 3 else np.nan
    out["share_slide_fc_pos"] = float((sl.fc > 0).mean())
    out["h2_down_z_by_window_half"] = s.assign(half=np.where(s.w.str[1:].astype(int) <= 13, "w1-13", "w14-18")).groupby("half").apply(
        lambda x: pd.Series({"n": len(x), "t": (lambda r: r.slope / r.stderr)(stats.linregress(x["z"], x["ex"])), "mean_ex": x["ex"].mean()}))
    return out
