def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        g = []
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            for i in range(0, n - 10, 10):
                g.append(c[i + 10] / c[i] - 1)
        drift[coin] = np.mean(g) if g else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol = r1.rolling(20).std()
            z = r1 / vol
            zf = z.shift(2)
            slide = (c / c.shift(2) - 1) / vol
            fwd10 = c.shift(-10) / c - 1
            fwd3 = c.shift(-3) / c - 1
            d = pd.DataFrame({"z0": z, "zf": zf, "slide": slide, "fwd10": fwd10, "fwd3": fwd3,
                              "agit": b["regime_agitation"], "trend": b["regime_trend"],
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "pos": b["postRebalance_current_allocation"]})
            d["coin"] = coin; d["win"] = w
            d["ex10"] = d["fwd10"] - drift[coin]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["zf", "slide", "fwd10"])

    def dedup(E):
        keep = []
        for (coin, win), e in E.groupby(["coin", "win"]):
            last = -99
            for idx in e.index:
                if idx - last >= 10:
                    keep.append(idx); last = idx
        return E.loc[keep]

    def summ(E, col="ex10"):
        E = E.dropna(subset=[col])
        if len(E) < 3:
            return pd.Series({"n": len(E)})
        s = E.groupby("day")[col].apply(lambda x: (x - E[col].mean()).sum())
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / max(G - 1, 1)) / len(E)
        return pd.Series({"n": len(E), "days": G, "mean": E[col].mean(), "t": E[col].mean() / se if se > 0 else np.nan,
                          "share_neg": (E[col] < 0).mean()})

    out = {}
    ev = dedup(D[D["zf"] <= -2])
    ev["slide_b"] = pd.cut(ev["slide"], [-99, -1, 0, 1, 99], labels=["slide<-1", "-1..0", "0..1", "rebound>1"])
    out["sharp fall events by agitation (ex10, long-side sign)"] = ev.groupby("agit").apply(summ)
    out["calm events by slide bucket"] = ev[ev.agit == "calm"].groupby("slide_b").apply(summ)
    out["agitated events by slide bucket"] = ev[ev.agit == "agitated"].groupby("slide_b").apply(summ)
    out["calm events slide<0 by trend"] = ev[(ev.agit == "calm") & (ev.slide < 0)].groupby("trend").apply(summ)
    ctrl = dedup(D[(D["zf"] > -1) & (D["slide"] <= -1.5)])
    out["control: 2d slide no sharp fall, by agitation"] = ctrl.groupby("agit").apply(summ)
    # fresh sharp falls (day 0) all regimes
    ev0 = dedup(D[D["z0"] <= -2])
    out["day-of sharp fall, by agit x trend (ex10)"] = ev0.groupby(["agit", "trend"]).apply(summ)
    # sharp rise days
    evu = dedup(D[D["z0"] >= 2])
    out["day-of sharp rise, by agit x trend (ex10)"] = evu.groupby(["agit", "trend"]).apply(summ)
    # spearman in calm
    cc = ev[ev.agit == "calm"]
    out["calm spearman slide vs ex10"] = str(stats.spearmanr(cc["slide"], cc["ex10"]))
    # book by weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["wd"] = pd.to_datetime(x["day"]).dt.weekday; dd.append(x)
    DD = pd.concat(dd)
    out["book return by weekday (bps)"] = DD.groupby("wd")["book_return"].agg(lambda s: s.mean() * 1e4)
    out["windows per coin, event counts calm"] = cc.groupby("coin").size()
    return out
