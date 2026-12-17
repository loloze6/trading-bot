def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(b)
            fwd = np.full(n, np.nan); fwd[:n-H] = c[H:] / c[:n-H] - 1
            r1 = pd.Series(c).pct_change()
            r10p = pd.Series(c).pct_change(10).values
            r20p = pd.Series(c).pct_change(20).values
            lo20 = b["low"].rolling(20).min().values; hi20 = b["high"].rolling(20).max().values
            lo90 = b["low"].rolling(90, min_periods=60).min().values
            vol20 = r1.rolling(20).std().values
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(n), "fwd": fwd,
                "r10p": r10p, "r20p": r20p, "pos20": (c - lo20) / (hi20 - lo20),
                "h90": c / lo90 - 1, "zr10": r10p / (vol20 * np.sqrt(10)),
                "inreg": (b["regime"] == "trending").values,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            df["grid"] = df["i"] % H == 0
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[A.grid & A.fwd.notna()].copy()
    drift = G.fwd.mean(); G["ex"] = G.fwd - drift
    def summ(g):
        x = g["ex"]; d = g.groupby("day")["ex"].sum(); nd = len(d)
        se = np.sqrt((d**2).sum()) / len(x) * np.sqrt(nd / (nd - 1)) if nd > 1 else np.nan
        return pd.Series({"n": len(x), "days": nd, "mean_ex": x.mean(), "t_day": x.mean() / se if se else np.nan})
    out = {}
    G["calm_nr"] = G.agit.eq("calm") & G.trend.isin(["choppy", "falling"])
    out["calm_nonrising_vs_rest"] = G.groupby("calm_nr").apply(summ)
    C = G[G.agit.eq("calm")]
    for v in ["pos20", "zr10", "r20p", "h90"]:
        for tr in ["choppy", "falling", "rising"]:
            S = C[C.trend.eq(tr)].dropna(subset=[v])
            if len(S) < 30: continue
            S = S.assign(q=pd.qcut(S[v].rank(method="first"), 3, labels=False))
            out[f"calm_{tr}_by_{v}_tercile"] = S.groupby("q").apply(summ).join(S.groupby("q")[v].mean())
    Ag = G[G.agit.eq("agitated")].dropna(subset=["zr10"])
    Ag = Ag.assign(q=pd.qcut(Ag["zr10"].rank(method="first"), 3, labels=False))
    out["agitated_by_zr10_tercile"] = Ag.groupby("q").apply(summ).join(Ag.groupby("q")["zr10"].mean())
    S = G.dropna(subset=["pos20"]); S = S.assign(top=S.pos20 > S.pos20.quantile(0.8))
    out["top_pos20_by_trend"] = S[S.top].groupby("trend").apply(summ)
    out["choppy_calm_by_window"] = G[G.trend.eq("choppy") & G.agit.eq("calm")].groupby("w").apply(summ)
    return out
