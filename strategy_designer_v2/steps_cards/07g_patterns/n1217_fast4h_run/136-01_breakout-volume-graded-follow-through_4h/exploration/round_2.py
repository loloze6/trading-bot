def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        drifts = {}
        for h in (3, 6):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            drifts[h] = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; v = b["volume"]
            prevhi = hi.shift(1).rolling(6).max()
            prevlo = lo.shift(1).rolling(6).min()
            lv = np.log(v / v.shift(1).rolling(30).mean())
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "window": w, "pos": np.arange(len(b)),
                "up": (c > prevhi).values, "dn": (c < prevlo).values, "lv": lv.values,
                "depth": (c / prevhi - 1).values, "ddepth": (prevlo / c - 1).values,
                "day": ts.dt.floor("D").values,
                "trend": b["regime_trend"].astype(str).values,
                "agit": b["regime_agitation"].astype(str).values,
                "alloc": b["postRebalance_current_allocation"].values})
            for h in (3, 6):
                df[f"x{h}"] = (c.shift(-h) / c - 1).values - drifts[h]
            rows.append(df)
    A = pd.concat(rows, ignore_index=True).dropna(subset=["lv"])

    def thin(d, h=3):
        keep = []
        for (cn, w), g in d.groupby(["coin", "window"]):
            last = -10**9
            for i, p in zip(g.index, g["pos"]):
                if p - last >= h:
                    keep.append(i); last = p
        return d.loc[keep]

    def ct(d, col):
        d = d.dropna(subset=[col])
        m = d[col].mean()
        s = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(d)
        return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean_%": round(m * 100, 3), "t_day": round(m / se, 2)})

    out = {}
    U = thin(A[A.up]).copy()
    U["reg"] = U["trend"] + " " + U["agit"]
    U["lv3"] = pd.qcut(U["lv"], 3, labels=["light", "mid", "heavy"])
    r = U.groupby(["reg", "lv3"], observed=True).apply(lambda g: ct(g, "x3"))
    out["up break x3 by regime x vol third (thinned, day-t)"] = r.unstack("lv3").round(2) if False else r
    # slope of x3 on lv within each regime
    sl = {}
    for reg, g in U.groupby("reg"):
        g = g.dropna(subset=["x3"])
        if len(g) > 50:
            res = stats.linregress(g["lv"], g["x3"])
            sl[reg] = {"n": len(g), "slope_%": res.slope * 100, "t": res.slope / res.stderr}
    out["up break slope x3 on lv by regime"] = pd.DataFrame(sl).T.round(3)
    D = thin(A[A.dn]).copy()
    D["reg"] = D["trend"] + " " + D["agit"]
    D["lv3"] = pd.qcut(D["lv"], 3, labels=["light", "mid", "heavy"])
    sl = {}
    for reg, g in D.groupby("reg"):
        g = g.dropna(subset=["x6"])
        if len(g) > 50:
            res = stats.linregress(g["lv"], g["x6"])
            sl[reg] = {"n": len(g), "slope_%": res.slope * 100, "t": res.slope / res.stderr}
    out["down break slope x6 on lv by regime"] = pd.DataFrame(sl).T.round(3)
    fa = D[D.reg == "falling agitated"]
    out["down break falling agitated x6 by vol third"] = fa.groupby("lv3", observed=True).apply(lambda g: ct(g, "x6"))
    out["down break all x6 by vol third"] = D.groupby("lv3", observed=True).apply(lambda g: ct(g, "x6"))
    # depth x volume for up breaks, thinned
    U["dq"] = pd.qcut(U["depth"], 3, labels=["shallow", "mid", "deep"])
    out["up break x3 depth x vol"] = U.groupby(["dq", "lv3"], observed=True).apply(lambda g: ct(g, "x3"))
    # light up break by agitation
    out["light up break x3 by agitation"] = U[U.lv3 == "light"].groupby("agit").apply(lambda g: ct(g, "x3"))
    out["heavy up break x3 by trend"] = U[U.lv3 == "heavy"].groupby("trend").apply(lambda g: ct(g, "x3"))
    # book daily returns by regime of coin-day
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            bb = bb.assign(day=pd.to_datetime(bb["timestamp"]).dt.floor("D"))
            last = bb.groupby("day").last()[["regime_trend", "regime_agitation"]]
            dd = d.assign(day=pd.to_datetime(d["day"]).dt.floor("D")).set_index("day").join(last.shift(1))
            br.append(dd)
    B = pd.concat(br)
    B["reg"] = B["regime_trend"].astype(str) + " " + B["regime_agitation"].astype(str)
    g = B.dropna(subset=["book_return"]).groupby("reg")
    out["book daily by prior regime"] = pd.DataFrame({"n": g.size(), "book_bps": g["book_return"].mean() * 1e4,
        "coin_bps": g["coin_return"].mean() * 1e4,
        "t_book": g["book_return"].mean() / (g["book_return"].std() / np.sqrt(g.size()))}).round(2)
    return out
