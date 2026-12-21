def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20).std()
            z = r / vol
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "z": z, "zlag2": z.shift(2),
                               "slide_z": (c / c.shift(2) - 1) / vol.shift(2),
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "day": ts.dt.floor("D"), "yr": ts.dt.year})
            for h in (10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    dr = {h: D[D["pos"] % h == 0].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean() for h in (10, 20)}
    def clus_t(E, col):
        m = E[col].mean()
        dev = (E[col] - m).groupby(E["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(E)
        return (len(E), E["day"].nunique(), round(m, 4), round(m / se, 3) if se > 0 else np.nan)
    def cases(mask, h):
        E = D[mask].dropna(subset=[f"f{h}", "slide_z"]).copy()
        E["cell"] = E["pos"] // h
        E = E.drop_duplicates(["coin", "w", "cell"])
        E["ex"] = E[f"f{h}"] - E["coin"].map(dr[h])
        return E
    calm = D["agit"] == "calm"
    for h in (10, 20):
        A = cases(calm & (D["zlag2"] <= -2), h)
        A["sq"] = pd.qcut(A["slide_z"].rank(method="first"), 3, labels=["deepest", "mid", "rebound"])
        out[f"calm sharp t-2 by slide tercile h{h}"] = pd.DataFrame({k: clus_t(g, "ex") for k, g in A.groupby("sq")}, index=["n", "days", "mean", "t"]).T
        rr = stats.spearmanr(A["slide_z"], A["ex"])
        out[f"calm sharp t-2 h{h} spearman slide_z"] = f"n {len(A)} rho {rr.correlation:.3f} p {rr.pvalue:.3f}"
        sl = A[A["slide_z"] <= 0]
        rr = stats.spearmanr(sl["slide_z"], sl["ex"])
        out[f"calm sharp t-2 slides only h{h} spearman"] = f"n {len(sl)} rho {rr.correlation:.3f} p {rr.pvalue:.3f}"
        B = cases(calm & (D["zlag2"] > -1) & (D["slide_z"] <= -2), h)
        out[f"calm 2d slide no sharp fall h{h}"] = str(clus_t(B, "ex"))
        C = cases(calm & (D["pos"] % h == 0), h)
        out[f"calm grid control h{h}"] = str(clus_t(C, "ex"))
        # sharp falls by year/trend in calm, lag2 slides
        S = A[A["slide_z"] <= 0]
        out[f"calm slide cases by trend h{h}"] = pd.DataFrame({k: clus_t(g, "ex") for k, g in S.groupby("trend") if len(g) >= 3}, index=["n", "days", "mean", "t"]).T
        out[f"calm slide cases by year h{h}"] = S.groupby("yr")["ex"].agg(["count", "mean"])
    # agitated sharp falls rebound by trend h10
    Ag = cases((D["agit"] == "agitated") & (D["z"] <= -2), 10)
    out["agitated sharp fall day0 h10 by trend"] = pd.DataFrame({k: clus_t(g, "ex") for k, g in Ag.groupby("trend") if len(g) >= 3}, index=["n", "days", "mean", "t"]).T
    rr = stats.spearmanr(-Ag["z"], Ag["ex"])
    out["agitated sharp fall h10 spearman(-z, ex)"] = f"n {len(Ag)} rho {rr.correlation:.3f} p {rr.pvalue:.3f}"
    return out
