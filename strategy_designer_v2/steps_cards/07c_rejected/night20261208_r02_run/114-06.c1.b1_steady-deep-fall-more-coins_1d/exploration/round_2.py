def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
            for h in [14, 28]:
                for i in range(0, n, h):
                    if i + h >= n or i < 28:
                        continue
                    d = dr[i - 27:i + 1]
                    loss = -d[d < 0]; gain = d[d > 0]
                    sm = 1 - np.sort(loss)[::-1][:3].sum() / loss.sum() if loss.sum() > 0 else np.nan
                    smu = 1 - np.sort(gain)[::-1][:3].sum() / gain.sum() if gain.sum() > 0 else np.nan
                    vol = np.nanstd(d)
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     fwd=c[i + h] / c[i] - 1, r28=c[i] / c[i - 28] - 1, sm=sm, smu=smu,
                                     z=(c[i] / c[i - 28] - 1) / (vol * np.sqrt(28)) if vol > 0 else np.nan,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df.groupby(["coin", "h"])["fwd"].transform("mean")

    def ct(s, days):
        g = s.groupby(days).sum(); n = s.notna().sum()
        se = np.sqrt(((g - s.mean() * s.groupby(days).count()) ** 2).sum()) / n
        return pd.Series({"mean": s.mean(), "t": s.mean() / se if se > 0 else np.nan, "n": n, "days": len(g)})

    out = {}
    res = []
    for h in [14, 28]:
        for ag in ["calm", "agitated"]:
            g = df[(df.h == h) & (df.ag == ag)]
            for side, gg in [("fall", g[g.r28 < 0]), ("rise", g[g.r28 > 0])]:
                s = ct(gg["ex"], gg["day"]); s["h"] = h; s["ag"] = ag; s["side"] = side
                s["sp_r28"] = stats.spearmanr(gg["r28"], gg["ex"])[0]
                s["sp_z"] = stats.spearmanr(gg["z"], gg["ex"])[0]
                col = "sm" if side == "fall" else "smu"
                s["sp_smooth"] = stats.spearmanr(gg[col], gg["ex"], nan_policy="omit")[0]
                res.append(s)
    out["by agitation, side"] = pd.DataFrame(res)

    res = []
    for h in [14, 28]:
        g = df[(df.h == h) & (df.r28 < 0)].copy()
        g["zq"] = pd.qcut(g["z"], 4, labels=False)
        for q, gg in g.groupby("zq"):
            s = ct(gg["ex"], gg["day"]); s["h"] = h; s["zq"] = q; s["z"] = gg.z.mean()
            res.append(s)
        gc = g[g.ag == "calm"].copy()
        gc["zq"] = pd.qcut(gc["z"], 3, labels=False)
        for q, gg in gc.groupby("zq"):
            s = ct(gg["ex"], gg["day"]); s["h"] = h; s["zq"] = "calm%d" % q; s["z"] = gg.z.mean()
            res.append(s)
    out["falls by vol-scaled depth (z)"] = pd.DataFrame(res)

    res = []
    g = df[(df.h == 28) & (df.r28 < 0) & (df.ag == "calm")]
    for k, gg in g.groupby("coin"):
        s = ct(gg["ex"], gg["day"]); s["coin"] = k; res.append(s)
    for k, gg in g.groupby(g.day.str[:4]):
        s = ct(gg["ex"], gg["day"]); s["coin"] = "y" + k; res.append(s)
    med = g["sm"].median()
    for lab, gg in [("smooth", g[g.sm >= med]), ("jumpy", g[g.sm < med])]:
        s = ct(gg["ex"], gg["day"]); s["coin"] = lab; res.append(s)
    out["calm falls h28 by coin/year/smooth"] = pd.DataFrame(res)
    return out
