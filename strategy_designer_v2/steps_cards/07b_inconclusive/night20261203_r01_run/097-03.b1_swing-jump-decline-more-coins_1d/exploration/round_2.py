def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    drift = {}
    for coin, ws in bars.items():
        for h in (5, 10, 20):
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1))
    rows = []
    allbars = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; fc = b["forecast"].fillna(0).values
            r1 = c.pct_change()
            r3 = c / c.shift(3) - 1
            sd20 = r1.rolling(20).std(); sd5 = r1.rolling(5).std()
            z3 = (r3 / (sd20 * np.sqrt(3))).values
            ratio = (sd5 / sd20 - 1).values
            r20 = (c / c.shift(20) - 1).values
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            # plan's bets
            bet = np.zeros(len(b), bool); lowest = 0.0
            for i in range(len(b)):
                if fc[i] >= 0:
                    lowest = 0.0; continue
                if fc[i] <= lowest - 2:
                    bet[i] = True; lowest = fc[i]
            allbars.append(dict(coin=coin, w=w, nbars=len(b), ra=ra.sum(), active=(fc < 0).sum(), bets=bet.sum()))
            for h in (5, 10, 20):
                fwd = (c.shift(-h) / c - 1).values
                cell = np.arange(len(b)) // h
                seen = set()
                for i in np.where(bet & ra)[0]:
                    if np.isnan(fwd[i]) or cell[i] in seen: continue
                    seen.add(cell[i])
                    rows.append(dict(coin=coin, w=w, h=h, fwd=fwd[i], fc=fc[i], z3=z3[i], ratio=ratio[i],
                                     r20=r20[i], yr=yr[i], day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    df["drift"] = [drift[(c, h)][0] for c, h in zip(df.coin, df.h)]
    df["sd"] = [drift[(c, h)][1] for c, h in zip(df.coin, df.h)]
    df["unus"] = -(df.fwd - df.drift); df["tot"] = -df.fwd; df["str"] = df.unus / df.sd

    def tday(g):
        n = len(g); m = g.unus.mean()
        dev = (g.unus - m).groupby(g.day).sum(); G = len(dev)
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n if G > 1 else np.nan
        return pd.Series(dict(n=n, days=G, unus=m, tot=g.tot.mean(), strength=g["str"].mean(),
                              t=m / se if se else np.nan))
    out = {"coverage": pd.DataFrame(allbars).groupby("coin")[["nbars", "ra", "active", "bets"]].sum()}
    out["plan_cases_by_h"] = df.groupby("h").apply(tday)
    d = df[df.h == 10].copy()
    out["h10_by_coin"] = d.groupby("coin").apply(tday)
    out["h10_by_year"] = d.groupby("yr").apply(tday)
    out["h10_by_window"] = d.groupby("w").apply(tday)
    d["fq"] = pd.qcut(d.fc.abs().rank(method="first"), 3, labels=["fc_small", "fc_mid", "fc_big"])
    out["h10_by_fc"] = d.groupby("fq").apply(tday)
    d["zq"] = pd.qcut(d.z3.rank(method="first"), 3, labels=["deep", "mid", "shallow"])
    out["h10_by_depth"] = d.groupby("zq").apply(tday)
    d["pq"] = pd.qcut(d.r20.rank(method="first"), 3, labels=["r20_low", "r20_mid", "r20_high"])
    out["h10_by_r20"] = d.groupby("pq").apply(tday)
    out["h10_corr"] = d[["unus", "fc", "z3", "ratio", "r20"]].corr()["unus"]
    return out
