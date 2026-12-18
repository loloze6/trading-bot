def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            closes = pd.concat([b["close"]] + [b[c] for c in oc], axis=1).astype(float)
            lr5 = np.log(closes / closes.shift(H))
            oth = lr5.iloc[:, 1:]
            def lead(row, top=True):
                r = row.dropna().sort_values(ascending=not top)
                if len(r) < 2: return np.nan
                k = int(np.ceil(len(r) / 3))
                return r.iloc[:k].mean()
            up = oth.apply(lambda r: lead(r, True), axis=1)
            dn = oth.apply(lambda r: lead(r, False), axis=1)
            othmean = oth.mean(axis=1)
            fwd = closes.shift(-H) / closes - 1
            lr = np.log(b["close"]).diff()
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "day": ts.dt.floor("D"),
                "year": ts.dt.year, "upmove": up, "dnmove": dn, "othmean": othmean, "own5": lr5.iloc[:, 0],
                "fown": fwd.iloc[:, 0], "fmkt": fwd.mean(axis=1),
                "vol30": lr.rolling(30).std() * np.sqrt(5),
                "agit": b["regime_agitation"], "trend": b["regime_trend"]}))
    d = pd.concat(rows, ignore_index=True)
    g = d[d.pos % H == 0].dropna(subset=["fown", "upmove", "othmean"]).copy()
    drift = g.groupby("coin")["fown"].mean()
    sd = g.groupby("coin")["fown"].std()
    g["unus"] = g["fown"] - g["coin"].map(drift)
    g["strength"] = g["unus"] / g["coin"].map(sd)
    g["othz"] = g["othmean"] / g["vol30"]  # other coins' 5d move scaled by coin's usual 5d swing
    def tday(x, col="unus"):
        x = x.dropna(subset=[col])
        s = x.groupby("day")[col].apply(lambda v: (v - x[col].mean()).sum())
        se = np.sqrt((s ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "days": x.day.nunique(), "mean_%": 100 * x[col].mean(),
                          "t_day": x[col].mean() / se if se > 0 else np.nan, "strength": x["strength"].mean()})
    out = {}
    g["q_oth"] = pd.qcut(g["othmean"], 5, labels=False)
    out["unusual fwd by others' mean 5d move quintile x agit"] = g.groupby(["agit", "q_oth"]).apply(tday).round(3)
    g["q_up"] = pd.qcut(g["upmove"], 5, labels=False)
    out["unusual fwd by leaders-up quintile x agit"] = g.groupby(["agit", "q_up"]).apply(tday).round(3)
    a = g[g.agit == "agitated"]
    out["agitated: top othmean quintile by trend"] = a[a.q_oth == 4].groupby("trend").apply(tday).round(3)
    out["agitated: top othmean quintile by year"] = a[a.q_oth == 4].groupby("year").apply(tday).round(3)
    out["agitated: top othmean quintile by coin"] = a[a.q_oth == 4].groupby("coin").apply(tday).round(3)
    out["agitated: bottom othmean quintile by year"] = a[a.q_oth == 0].groupby("year").apply(tday).round(3)
    # graded: signed others' move vs unusual fwd, agitated
    a2 = a.dropna(subset=["othz"])
    out["agitated spearman othz vs unus"] = pd.Series(stats.spearmanr(a2.othz, a2.unus))
    out["calm spearman othz vs unus"] = pd.Series(stats.spearmanr(*g[g.agit=="calm"].dropna(subset=["othz"])[["othz","unus"]].T.values))
    # own 5d move vs unusual in agitated (own momentum)
    a["q_own"] = pd.qcut(a["own5"], 5, labels=False)
    out["agitated: unusual by own 5d move quintile"] = a.groupby("q_own").apply(tday).round(3)
    # windows split for top quintile agitated
    out["agitated top othmean by window"] = a[a.q_oth == 4].groupby("w").apply(tday).round(3)
    return out
