def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            h, l, c, v = b["high"], b["low"], b["close"], b["volume"]
            ph = h.shift(1).rolling(6).max(); pl = l.shift(1).rolling(6).min()
            mr = (h - l).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            n = len(b)
            d = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]), "pos": np.arange(n),
                "ts": pd.to_datetime(b["timestamp"]),
                "up_brk": (c - ph) / mr, "dn_brk": (pl - c) / mr,
                "vr": vr, "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "r3": c.shift(-3) / c - 1,
                "r1": c.shift(-1) / c - 1,
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D"); D["hour"] = D["ts"].dt.hour; D["year"] = D["ts"].dt.year
    grid = D[D["pos"] % 3 == 0]
    drift = grid.groupby("coin")["r3"].mean()
    D["ex"] = D["r3"] - D["coin"].map(drift)
    D = D.dropna(subset=["ex", "vr", "up_brk", "dn_brk"])
    def tclu(x, day):
        x = pd.Series(np.asarray(x, float)); day = np.asarray(day)
        m = x.mean(); dev = (x - m).groupby(day).sum(); G = len(dev)
        if G < 3: return np.nan
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / len(x)
        return m / se
    def summ(x):
        return pd.Series({"n": len(x), "days": x.day.nunique(), "ex%": x.ex.mean()*100, "t": tclu(x.ex, x.day)})
    out = {}
    # A: heavy breaks by hour (bars of one hour are 6 bars apart: no overlap at 3 bars)
    uh = D[(D.up_brk > 0) & (D.vr >= 1.5)]
    dh = D[(D.dn_brk > 0) & (D.vr >= 1.5)]
    out["heavy upbreak by hour (long ex)"] = uh.groupby("hour").apply(summ).round(3)
    out["heavy dnbreak by hour (long ex)"] = dh.groupby("hour").apply(summ).round(3)
    # B: heavy down break by agitation, three grid offsets
    res = {}
    for off in (0, 1, 2):
        g = dh[dh["pos"] % 3 == off]
        for a, y in g.groupby("agit"):
            res[(off, a)] = summ(y)
    out["heavy dnbreak by agitation and grid offset"] = pd.DataFrame(res).T.round(3)
    g = dh[dh["pos"] % 3 == 0]
    calm = g[g.agit == "calm"].copy()
    calm["dq"] = pd.qcut(calm.dn_brk, 3, labels=False); calm["vq"] = pd.qcut(calm.vr, 3, labels=False)
    out["calm heavy dnbreak by depth tercile"] = calm.groupby("dq").apply(summ).round(3)
    out["calm heavy dnbreak by vol tercile"] = calm.groupby("vq").apply(summ).round(3)
    out["calm heavy dnbreak by trend"] = calm.groupby("trend").apply(summ).round(3)
    calm["half"] = np.where(calm.wn <= 12, "w1-12", "w13-18")
    out["calm heavy dnbreak by half"] = calm.groupby("half").apply(summ).round(3)
    out["calm heavy dnbreak by coin"] = calm.groupby("coin").apply(summ).round(3)
    # C: hour-12 heavy upbreak grading and by half
    u12 = uh[uh.hour == 12].copy()
    u12["half"] = np.where(u12.wn <= 12, "w1-12", "w13-18")
    out["hour12 heavy upbreak by half"] = u12.groupby("half").apply(summ).round(3)
    u12["dq"] = pd.qcut(u12.up_brk, 3, labels=False)
    out["hour12 heavy upbreak by depth tercile"] = u12.groupby("dq").apply(summ).round(3)
    # all bars: 3-bar excess after any bar by hour (baseline)
    out["all bars by hour"] = D.groupby("hour").apply(summ).round(3)
    return out
