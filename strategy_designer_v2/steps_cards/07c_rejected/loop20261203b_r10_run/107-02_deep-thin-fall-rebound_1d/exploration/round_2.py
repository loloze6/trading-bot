def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = np.log(c).diff()
            ret3 = c / c.shift(3) - 1
            sd3 = r1.rolling(20).std() * np.sqrt(3)
            vr = v.rolling(3).mean() / v.shift(3).rolling(20).mean()
            ret20 = c / c.shift(20) - 1
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "ret3": ret3, "z3": ret3 / sd3, "vr": vr, "ret20": ret20})
            for h in [5, 10, 20]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    def st(x):
        x = x.dropna()
        return len(x), x.mean(), (x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan)
    for h in [5, 10, 20]:
        g = D[(D.pos % h == 0) & D[f"f{h}"].notna()].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift)
        g["reg"] = g.trend.astype(str) + "_" + g.agit.astype(str)
        if h == 5:
            out["h5_by_regime"] = g.groupby("reg").ex.agg(["count", "mean"])
        cc = g[g.cc & g.ret3.notna() & g.vr.notna()]
        fall = cc[cc.ret3 < 0]
        med = fall.vr.median()
        for name, s in [("cc_all", cc), ("cc_fall", fall), ("fall_light", fall[fall.vr <= med]), ("fall_heavy", fall[fall.vr > med])]:
            n, m, t = st(s.ex); res.append((h, name, n, m, t))
        # the tested forecast reading: z3 fall / vr
        x = (-fall.z3.clip(upper=0)) / fall.vr
        m = x.notna() & fall.ex.notna()
        if m.sum() > 3:
            lr = stats.linregress(x[m], fall.ex[m]); res.append((h, "slope_ex_on_fall_over_vr", int(m.sum()), lr.slope, lr.slope / lr.stderr))
        # position of 3-day fall within 20-day context: fall after 20d rise vs after 20d fall
        up = fall[fall.ret20 > 0]; dn = fall[fall.ret20 <= 0]
        for name, s in [("fall_after_20d_up", up), ("fall_after_20d_down", dn)]:
            n, mm, t = st(s.ex); res.append((h, name, n, mm, t))
        # all cc bars: volume ratio slope regardless of direction
        mm2 = cc.vr.notna() & cc.ex.notna()
        lr = stats.linregress(np.log(cc.vr[mm2]), cc.ex[mm2]); res.append((h, "cc_slope_ex_on_logvr", int(mm2.sum()), lr.slope, lr.slope / lr.stderr))
        mm3 = cc.ret20.notna()
        lr = stats.linregress(cc.ret20[mm3], cc.ex[mm3]); res.append((h, "cc_slope_ex_on_ret20", int(mm3.sum()), lr.slope, lr.slope / lr.stderr))
    out["table"] = pd.DataFrame(res, columns=["h", "group", "n", "mean_or_slope", "t"])
    return out
