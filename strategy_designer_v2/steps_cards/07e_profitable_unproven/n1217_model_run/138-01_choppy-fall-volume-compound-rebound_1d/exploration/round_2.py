def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    cases = []
    for c, ws in bars.items():
        drift = {}
        for h in [1, 2]:
            v = []
            for w, b in ws.items():
                cl = b["close"].values
                n = len(cl[0::h]); m = len(cl[h::h]); k = min(n, m)
                v += list(cl[h::h][:k] / cl[0::h][:k] - 1)
            drift[h] = np.nanmean(v)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            r = b.close.pct_change(); sd = r.rolling(20).std()
            vr = b.volume / b.volume.rolling(20).mean()
            for h in [1, 2]:
                fwd = b.close.shift(-h) / b.close - 1
                idx = np.arange(0, len(b), h)
                df = pd.DataFrame({"fall": -r / sd, "vr": vr, "ex": fwd - drift[h], "tot": fwd, "ret1": r,
                                   "tr": b.regime_trend, "ag": b.regime_agitation, "day": b.timestamp,
                                   "year": pd.to_datetime(b.timestamp).dt.year}).iloc[idx]
                df["h"] = h; df["coin"] = c; df["win"] = w
                cases.append(df)
    C = pd.concat(cases).dropna(subset=["fall", "vr", "ex"])
    C = C[C.ret1 < 0]

    def reg(df, cols):
        X = np.column_stack([np.ones(len(df))] + [df[k].values for k in cols]); y = df.ex.values
        bta, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ bta
        days = pd.factorize(df.day)[0]; XtX = np.linalg.inv(X.T @ X)
        S = np.zeros((X.shape[1], X.shape[1]))
        for dd in np.unique(days):
            m = days == dd; u = X[m].T @ e[m]; S += np.outer(u, u)
        V = XtX @ S @ XtX
        o = {"n": len(df), "days": len(np.unique(days)), "mean_ex_pct": y.mean() * 100}
        for i, k in enumerate(cols):
            o[f"b_{k}"] = bta[i + 1]; o[f"t_{k}"] = bta[i + 1] / np.sqrt(V[i + 1, i + 1])
        return o

    res = {}
    for h in [1, 2]:
        for tr in ["choppy", "rising", "falling"]:
            d = C[(C.h == h) & (C.tr == tr)]
            if len(d) > 30: res[f"h{h}_{tr}"] = reg(d, ["fall"])
        for ag in ["agitated", "calm", "unknown"]:
            d = C[(C.h == h) & (C.tr == "choppy") & (C.ag == ag)]
            if len(d) > 30: res[f"h{h}_choppy_{ag}"] = reg(d, ["fall"])
    out["fall_slope_by_regime"] = pd.DataFrame(res).T.round(4)

    d = C[(C.h == 2) & (C.tr == "choppy")].copy()
    d["half"] = np.where(d.year <= 2020, "to2020", "from2021")
    out["h2_choppy_fall_by_half"] = pd.DataFrame({k: reg(g, ["fall"]) for k, g in d.groupby("half")}).T.round(4)
    d["fq"] = pd.qcut(d.fall, 4, labels=["q1", "q2", "q3", "q4"])
    out["h2_choppy_by_fall_quartile"] = d.groupby("fq").agg(n=("ex", "size"), mean_ex_pct=("ex", lambda x: x.mean() * 100),
        mean_tot_pct=("tot", lambda x: x.mean() * 100), mean_fall=("fall", "mean"))
    d["vq"] = pd.qcut(d.vr, 3, labels=["lowV", "midV", "highV"])
    big = d[d.fq == "q4"]
    out["h2_bigfall_by_volume"] = big.groupby("vq").agg(n=("ex", "size"), mean_ex_pct=("ex", lambda x: x.mean() * 100),
        coins=("coin", "nunique"), days=("day", "nunique"))
    # rising / falling quartile view for comparison
    for tr in ["rising", "falling"]:
        e = C[(C.h == 2) & (C.tr == tr)].copy()
        e["fq"] = pd.qcut(e.fall, 4, labels=["q1", "q2", "q3", "q4"])
        out[f"h2_{tr}_by_fall_quartile"] = e.groupby("fq").agg(n=("ex", "size"), mean_ex_pct=("ex", lambda x: x.mean() * 100))
    return out
