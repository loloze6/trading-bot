def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = h - l
            mr = rng.rolling(20).mean().shift(1)
            low20 = l.rolling(20).min().shift(1)
            ar = c.pct_change().abs().rolling(20).mean().shift(1)
            f = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "cc": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values,
                "pierce": ((l < low20) & (c >= low20)).values,
                "depth": ((low20 - l) / mr).values,
                "reclaim": ((c - low20) / mr).values,
                "lowshadow": ((np.minimum(o, c) - l) / mr).values,
                "ret5": ((c / c.shift(5) - 1) / ar).values,
                "ret3": ((c / c.shift(3) - 1) / ar).values,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
            })
            for H in [1, 3, 5, 10]:
                f["f%d" % H] = (c.shift(-H) / c - 1).values
                g = np.zeros(len(b), bool); g[np.arange(0, len(b), H)] = True
                f["g%d" % H] = g
            frames.append(f)
    df = pd.concat(frames, ignore_index=True)
    for H in [1, 3, 5, 10]:
        m = df[df["g%d" % H]].groupby("coin")["f%d" % H].mean()
        df["u%d" % H] = df["f%d" % H] - df["coin"].map(m)
    cc = df[df.cc]
    # signal days (all pierce days in cc, not grid): depth and reclaim
    p = cc[cc.pierce]
    out["pierce days cc n"] = len(p)
    out["pierce cc means by H"] = pd.DataFrame({H: [p["u%d" % H].mean(), p["u%d" % H].count(),
        p["u%d" % H].mean() / (p["u%d" % H].std() / np.sqrt(p["u%d" % H].count()))] for H in [1, 3, 5, 10]},
        index=["mean", "n", "t"]).round(4)
    if len(p) >= 8:
        for col in ["depth", "reclaim", "lowshadow"]:
            med = p[col].median()
            out["pierce split " + col] = p.assign(hi=p[col] > med).groupby("hi")[["u1", "u3", "u5", "u10"]].mean().round(4)
    # pierce in other regimes
    o = df[~df.cc & df.pierce]
    out["pierce other regimes"] = o[["u1", "u3", "u5", "u10"]].agg(["mean", "count"]).round(4)
    # deep 5-day fall in cc: grids per H, terciles of ret5
    res = []
    for H in [3, 5, 10]:
        d = cc[cc["g%d" % H]].dropna(subset=["ret5", "u%d" % H])
        d = d.assign(b=pd.qcut(d["ret5"].rank(method="first"), 3, labels=False))
        for k, gg in d.groupby("b"):
            x = gg["u%d" % H]
            res.append({"H": H, "tercile": k, "mean": x.mean(), "n": len(x),
                        "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    out["cc ret5 terciles"] = pd.DataFrame(res).round(4)
    # graded: correlation of ret5 with u5 on grid, cc vs other
    for name, d in [("cc", cc), ("other", df[~df.cc])]:
        d = d[d["g5"]].dropna(subset=["ret5", "u5"])
        r, pv = stats.spearmanr(d["ret5"], d["u5"])
        out["spearman ret5 u5 " + name] = "rho %.3f p %.3f n %d" % (r, pv, len(d))
    # by coin for deep fall tercile H=5
    d = cc[cc["g5"]].dropna(subset=["ret5", "u5"])
    d = d.assign(low=d["ret5"] < d["ret5"].quantile(1/3))
    out["cc deep fall by coin H5"] = d[d.low].groupby("coin")["u5"].agg(["mean", "count"]).round(4)
    out["cc lowshadow spearman u3 grid"] = "rho %.3f p %.3f" % stats.spearmanr(
        cc[cc.g3].dropna(subset=["lowshadow", "u3"])["lowshadow"], cc[cc.g3].dropna(subset=["lowshadow", "u3"])["u3"])
    return out
