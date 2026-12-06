def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in (3, 5, 10, 20):
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1), len(rs))
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            r3 = c / c.shift(3) - 1
            sd20 = r1.rolling(20).std()
            sd5 = r1.rolling(5).std()
            z3 = r3 / (sd20 * np.sqrt(3))
            ratio = sd5 / sd20 - 1
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in (3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                cell = np.arange(len(b)) // h
                ok = ra & (r3 < 0) & fwd.notna() & z3.notna()
                sub = pd.DataFrame({"cell": cell, "ok": ok, "fwd": fwd, "z3": z3, "ratio": ratio,
                                    "fc": b["forecast"], "yr": yr, "ts": b["timestamp"]})[ok]
                sub = sub.groupby("cell").head(1)
                for _, r in sub.iterrows():
                    rows.append(dict(coin=coin, w=w, h=h, fwd=r.fwd, z3=r.z3, ratio=r.ratio,
                                     fc=r.fc, yr=r.yr, day=str(r.ts)[:10]))
    df = pd.DataFrame(rows)
    df["drift"] = [drift[(c, h)][0] for c, h in zip(df.coin, df.h)]
    df["sd"] = [drift[(c, h)][1] for c, h in zip(df.coin, df.h)]
    df["unus"] = -(df.fwd - df.drift)
    df["tot"] = -df.fwd
    df["str"] = df.unus / df.sd

    def tday(g):
        d = g.groupby("day")["unus"].sum()
        n = len(g); G = len(d)
        m = g.unus.mean()
        dev = (g.unus - m).groupby(g.day).sum()
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n if G > 1 else np.nan
        return pd.Series(dict(n=n, days=G, unus=m, tot=g.tot.mean(), strength=g["str"].mean(),
                              t=m / se if se else np.nan))
    out = {}
    out["by_h"] = df.groupby("h").apply(tday)
    d10 = df[df.h == 10].copy()
    d10["zq"] = pd.qcut(d10.z3, 4, labels=["deepest", "q2", "q3", "shallow"])
    d10["rq"] = pd.qcut(d10.ratio, 4, labels=["r_low", "r2", "r3", "r_high"])
    out["h10_by_depth"] = d10.groupby("zq").apply(tday)
    out["h10_by_ratio"] = d10.groupby("rq").apply(tday)
    out["h10_by_coin"] = d10.groupby("coin").apply(tday)
    out["h10_by_year"] = d10.groupby("yr").apply(tday)
    out["h10_fc_short_vs_flat"] = d10.groupby(d10.fc < 0).apply(tday)
    for h in (5, 20):
        dh = df[df.h == h].copy()
        dh["zq"] = pd.qcut(dh.z3, 4, labels=["deepest", "q2", "q3", "shallow"])
        out[f"h{h}_by_depth"] = dh.groupby("zq").apply(tday)
    out["corr_z3_unus_by_h"] = df.groupby("h").apply(lambda g: g[["z3", "unus"]].corr().iloc[0, 1])
    out["corr_ratio_unus_by_h"] = df.groupby("h").apply(lambda g: g[["ratio", "unus"]].corr().iloc[0, 1])
    return out
