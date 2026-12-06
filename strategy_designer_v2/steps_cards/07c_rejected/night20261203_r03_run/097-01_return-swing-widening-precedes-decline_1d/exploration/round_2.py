def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sw = r.rolling(10).std() / r.rolling(90).std() - 1
            dn = r.clip(upper=0)
            dsw = np.sqrt((dn**2).rolling(10).mean()) / np.sqrt((dn**2).rolling(90).mean()) - 1
            ret10 = c / c.shift(10) - 1
            ret5 = c / c.shift(5) - 1
            hi = c.rolling(20).max()
            dd20 = c / hi - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fc = b["forecast"].astype(float)
            for h in (5, 7, 10, 15):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "rc": rc.values[idx], "sw": sw.values[idx],
                                  "dsw": dsw.values[idx], "fc": fc.values[idx], "ret10": ret10.values[idx],
                                  "ret5": ret5.values[idx], "dd20": dd20.values[idx], "fwd": fwd.values[idx],
                                  "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx]})
                rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["fwd"])
    D = D.join(D.groupby(["coin", "h"])["fwd"].mean().rename("drift"), on=["coin", "h"])
    D = D.join(D.groupby(["coin", "h"])["fwd"].std().rename("usual"), on=["coin", "h"])
    D["ex"] = D["fwd"] - D["drift"]
    D["str"] = D["ex"] / D["usual"]
    R = D[D.rc & D.sw.notna()].copy()
    out = {}
    def reg(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 6: return (len(g), np.nan, np.nan)
        s = stats.linregress(g[x], g["ex"]); return (len(g), s.slope, s.slope / s.stderr)
    t = []
    for h, g in R.groupby("h"):
        g = g.copy()
        g["sw_pos"] = g["sw"].clip(lower=0)
        g["sw_x_fall"] = g["sw"].clip(lower=0) * (-g["ret10"]).clip(lower=0)
        g["dsw_pos"] = g["dsw"].clip(lower=0)
        g["dd20"] = g["dd20"]
        for x in ("sw", "sw_pos", "dsw", "dsw_pos", "sw_x_fall", "ret10", "ret5", "dd20"):
            n, s, tt = reg(g, x)
            t.append({"h": h, "x": x, "n": n, "slope": s, "t": tt})
    out["rc: predictors of excess fwd"] = pd.DataFrame(t).round(4)
    # widened side only (sw>0): mean excess and strength, by h
    t = []
    for h, g in R.groupby("h"):
        for lab, gg in (("sw>0", g[g.sw > 0]), ("sw<=0", g[g.sw <= 0]), ("sw>0 & ret10<0", g[(g.sw > 0) & (g.ret10 < 0)]),
                        ("sw>0 & ret10>=0", g[(g.sw > 0) & (g.ret10 >= 0)]), ("fc<0", g[g.fc < 0])):
            if len(gg) > 1:
                t.append({"h": h, "grp": lab, "n": len(gg), "ex": gg.ex.mean(), "fwd": gg.fwd.mean(),
                          "strength": gg.str.mean(), "t": gg.ex.mean() / gg.ex.std() * np.sqrt(len(gg)),
                          "share_up": (gg.fwd > 0).mean()})
    out["rc: groups by h"] = pd.DataFrame(t).round(4)
    # by coin at h10
    t = []
    for cn, gg in R[R.h == 10].groupby("coin"):
        n, s, tt = reg(gg, "sw")
        t.append({"coin": cn, "n": n, "slope": s, "t": tt, "mean_ex_swpos": gg[gg.sw > 0].ex.mean()})
    out["rc h10 sw slope by coin"] = pd.DataFrame(t)
    # other regimes, h5 and h10
    t = []
    A = D[D.sw.notna()]
    for (h, tr, ag), gg in A[A.h.isin([5, 10])].groupby(["h", "trend", "agit"]):
        n, s, tt = reg(gg, "sw")
        t.append({"h": h, "trend": tr, "agit": ag, "n": n, "slope": s, "t": tt})
    out["sw slope by regime"] = pd.DataFrame(t).round(4)
    return out
