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
            vnear = v.rolling(3).mean()
            vfar = v.shift(3).rolling(20).mean()
            vr = vnear / vfar
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "ret3": ret3, "z3": ret3 / sd3, "vr": vr,
                              "fc": b["forecast"].astype(float)})
            for h in [1, 3, 5, 10]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in [1, 3, 5, 10]:
        g = D[(D.pos % h == 0) & D[f"f{h}"].notna()].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift)
        g["usd"] = g.coin.map(g.groupby("coin")[f"f{h}"].std())
        cc = g[g.cc & g.ret3.notna() & g.vr.notna()]
        fall = cc[cc.ret3 < 0]
        rise = cc[cc.ret3 >= 0]
        def st(x):
            x = x.dropna()
            return len(x), x.mean(), (x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan)
        for name, s in [("cc_all", cc), ("cc_fall", fall), ("cc_rise", rise)]:
            n, m, t = st(s.ex); res.append((h, name, n, m, t))
        # fall by vol ratio tercile
        q = fall.vr.quantile([1/3, 2/3]).values
        for lab, s in [("fall_lightvol", fall[fall.vr <= q[0]]), ("fall_midvol", fall[(fall.vr > q[0]) & (fall.vr <= q[1])]), ("fall_heavyvol", fall[fall.vr > q[1]])]:
            n, m, t = st(s.ex); res.append((h, lab, n, m, t))
        qz = fall.z3.quantile([1/3, 2/3]).values
        for lab, s in [("fall_deep", fall[fall.z3 <= qz[0]]), ("fall_mid", fall[(fall.z3 > qz[0]) & (fall.z3 <= qz[1])]), ("fall_shallow", fall[fall.z3 > qz[1]])]:
            n, m, t = st(s.ex); res.append((h, lab, n, m, t))
        qr = rise.vr.quantile([0.5]).values[0]
        for lab, s in [("rise_lightvol", rise[rise.vr <= qr]), ("rise_heavyvol", rise[rise.vr > qr])]:
            n, m, t = st(s.ex); res.append((h, lab, n, m, t))
        for lab, x in [("slope_ex_on_logvr_falls", np.log(fall.vr)), ("slope_ex_on_z3_falls", fall.z3), ("slope_ex_on_z3_all", cc.z3)]:
            yy = (fall if "falls" in lab else cc).ex
            m = x.notna() & yy.notna()
            lr = stats.linregress(x[m], yy[m]); res.append((h, lab, int(m.sum()), lr.slope, lr.slope / lr.stderr))
        if h == 5:
            f5 = fall.copy()
            f5["light"] = f5.vr <= f5.vr.median()
            out["h5_fall_by_coin_light"] = f5.groupby(["coin", "light"]).ex.agg(["count", "mean"])
            out["h5_fall_by_year"] = f5.groupby("year").ex.agg(["count", "mean"])
            out["h5_cc_by_coin"] = cc.groupby("coin").ex.agg(["count", "mean"])
            out["h5_usualmove"] = g.groupby("coin").usd.first()
    out["table"] = pd.DataFrame(res, columns=["h", "group", "n", "mean_or_slope", "t"])
    return out
