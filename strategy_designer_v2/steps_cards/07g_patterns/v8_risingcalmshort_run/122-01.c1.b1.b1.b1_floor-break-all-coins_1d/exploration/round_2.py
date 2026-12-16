def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10, 20]
    drift = {h: {} for h in H}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                allr[h] += list(c[idx + h] / c[idx] - 1)
        for h in H:
            drift[h][coin] = np.mean(allr[h]) if allr[h] else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; lo = b["low"]; hi = b["high"]; op = b["open"]
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            ts = pd.to_datetime(b["timestamp"])
            f["day"] = ts.dt.floor("D").astype("int64"); f["year"] = ts.dt.year
            r1 = c.pct_change(); vol = r1.rolling(20).std()
            f["r1s"] = r1 / vol
            f["volr"] = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            f["low20"] = c < lo.shift(1).rolling(20).min()
            f["low10"] = c < lo.shift(1).rolling(10).min()
            f["dlow20"] = (c / lo.shift(1).rolling(20).min() - 1) / vol
            f["upthrust"] = (hi > hi.shift(1).rolling(20).max()) & (c < op)
            f["uprev_depth"] = ((hi - c) / (hi - lo)).where(f["upthrust"])
            f["bigdown"] = f["r1s"] < -2
            f["heavydown"] = (r1 < 0) & (f["volr"] > 1.5)
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in H:
                f[f"u{h}"] = c.shift(-h) / c - 1 - drift[h][coin]
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)

    def events(mask, h):
        sel = []
        for (coin, w), g in F[mask].groupby(["coin", "win"]):
            last = -10**9
            for i, p in zip(g.index, g["pos"]):
                if p - last >= h:
                    sel.append(i); last = p
        E = F.loc[sel].dropna(subset=[f"u{h}"])
        return E

    def tday(E, col):
        s = E.groupby("day")[col].sum(); n = E.groupby("day")[col].size()
        m = E[col].mean(); G = len(s)
        dev = (E[col] - m).groupby(E["day"]).sum()
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / len(E) if G > 1 else np.nan
        return m / se if se else np.nan, G

    res = []
    for name in ["low20", "low10", "bigdown", "heavydown", "upthrust"]:
        for h in H:
            E = events(F["rc"] & F[name].fillna(False), h)
            if len(E) < 5: continue
            t, G = tday(E, f"u{h}")
            res.append({"event": name, "h": h, "short_unusual": -E[f"u{h}"].mean(), "t_short": -t,
                        "n": len(E), "days": G, "share_fall": (E[f"u{h}"] < 0).mean()})
    out["rc events short unusual"] = pd.DataFrame(res).round(4)

    # grading within events
    gr = []
    for name, feat in [("bigdown", "r1s"), ("low20", "dlow20"), ("heavydown", "volr"), ("upthrust", "uprev_depth"), ("heavydown", "r1s")]:
        for h in [5, 10]:
            E = events(F["rc"] & F[name].fillna(False), h).dropna(subset=[feat])
            if len(E) < 10: continue
            rho = stats.spearmanr(E[feat], -E[f"u{h}"]).correlation
            gr.append({"event": name, "feat": feat, "h": h, "spearman_with_short": rho, "n": len(E)})
    out["grading"] = pd.DataFrame(gr).round(3)

    # low-r1s quintile effect by year (grid h=5) in rc
    G5 = F[F["rc"] & (F["pos"] % 5 == 0)].dropna(subset=["u5", "r1s"])
    q = pd.qcut(G5["r1s"].rank(method="first"), 5, labels=False)
    G5 = G5.assign(q=q)
    out["rc grid5 low r1s q1 by year"] = G5[G5["q"] == 0].groupby("year")["u5"].agg(["mean", "count"]).round(4)
    out["rc grid5 high r1s q5 by year"] = G5[G5["q"] == 4].groupby("year")["u5"].agg(["mean", "count"]).round(4)

    # book on positions by trade
    T = pd.concat([t.assign(coin=c, win=w) for c, ws in data["trades"].items() for w, t in ws.items() if len(t)], ignore_index=True)
    T["ef"] = T["entry_forecast"]
    out["trades by forecast half"] = T.groupby(T["ef"] < T["ef"].median())["net_profit_loss_percent"].agg(["mean", "count", "median"]).round(3)
    out["trades overall"] = pd.Series({"mean": T["net_profit_loss_percent"].mean(), "n": len(T),
                                       "share_win": (T["net_profit_loss_percent"] > 0).mean()}).round(3)
    return out
