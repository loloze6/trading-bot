import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cols = ["close"] + [c for c in b.columns if c.startswith("other_close_")]
            C = b[cols].astype(float)
            ts = pd.to_datetime(b["timestamp"])
            for P in (3,):
                rP = np.log(C / C.shift(P))
                mkt = rP.mean(axis=1, skipna=True)
                breadth = (rP.gt(0).sum(axis=1) - rP.lt(0).sum(axis=1)) / rP.notna().sum(axis=1)
                gap = mkt - rP["close"]
                mz = mkt / mkt.abs().shift(1).rolling(60, min_periods=20).mean()
                for H in (3, 5, 10):
                    fwd = b["close"].shift(-H) / b["close"] - 1
                    fm = (C.shift(-H) / C - 1).drop(columns="close").mean(axis=1)
                    idx = np.arange(0, len(b), H)
                    rows.append(pd.DataFrame({"coin": coin, "w": w, "H": H,
                        "fwd": fwd.iloc[idx].values, "fmkt": fm.iloc[idx].values,
                        "mz": mz.iloc[idx].values, "breadth": breadth.iloc[idx].values,
                        "gap": gap.iloc[idx].values,
                        "day": ts.dt.floor("D").iloc[idx].values, "yr": ts.dt.year.iloc[idx].values,
                        "trend": b["regime_trend"].iloc[idx].values,
                        "agit": b["regime_agitation"].iloc[idx].values}))
    D = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "mz"])
    D["ex"] = D["fwd"] - D.groupby(["coin", "H"])["fwd"].transform("mean")
    D["exm"] = D["fmkt"] - D.groupby(["coin", "H"])["fmkt"].transform("mean")
    D["rel"] = D["fwd"] - D["fmkt"]

    def tcl(v, days):
        v = pd.Series(np.asarray(v, float)); dd = np.asarray(days)
        m = v.mean(); n = len(v)
        s = (v - m).groupby(dd).sum(); G = len(s)
        if G < 3: return (m, np.nan, n, G)
        se = np.sqrt((s**2).sum() * G / (G - 1)) / n
        return (m, m / se, n, G)

    out = {}
    r = []
    for H in (3, 5, 10):
        S = D[D.H == H].copy()
        S["q"] = pd.qcut(S["mz"], 5, labels=False)
        for q, g in S.groupby("q"):
            m, t, n, G = tcl(g["ex"], g["day"]); m2, t2, _, _ = tcl(g["rel"], g["day"])
            r.append({"H": H, "mzq": q, "mz": g["mz"].mean(), "ex%": m*100, "t": t, "rel%": m2*100, "t_rel": t2, "n": n, "days": G})
    out["mz_quintiles_by_H"] = pd.DataFrame(r)

    S = D[D.H == 3].copy()
    S["q"] = pd.qcut(S["mz"], 5, labels=False)
    T = S[S.q == 4]
    r = []
    for key in ["yr", "trend", "agit", "coin", "w"]:
        for k, g in T.groupby(key):
            m, t, n, G = tcl(g["ex"], g["day"])
            r.append({"by": key, "k": k, "ex%": m*100, "t": t, "n": n})
    out["top_quintile_H3_by_group"] = pd.DataFrame(r)
    # within top quintile: graded? breadth? laggard?
    r = []
    T = T.copy()
    T["mzh"] = pd.qcut(T["mz"], 2, labels=["lower", "upper"])
    T["brh"] = pd.qcut(T["breadth"].rank(method="first"), 2, labels=["narrower", "broader"])
    T["lag"] = np.where(T["gap"] > 0, "laggard", "leader")
    for key in ["mzh", "brh", "lag"]:
        for k, g in T.groupby(key, observed=True):
            m, t, n, G = tcl(g["ex"], g["day"]); m2, t2, _, _ = tcl(g["rel"], g["day"])
            r.append({"by": key, "k": k, "ex%": m*100, "t": t, "rel%": m2*100, "t_rel": t2, "n": n})
    out["top_quintile_H3_splits"] = pd.DataFrame(r)
    # continuous grade on rises only: corr of mz with ex, mz>0
    P = S[S.mz > 0]
    out["H3_rises_spearman_mz_ex"] = float(P["mz"].corr(P["ex"], method="spearman"))
    Nn = S[S.mz < 0]
    out["H3_falls_spearman_mz_ex"] = float(Nn["mz"].corr(Nn["ex"], method="spearman"))
    out["coin_usual_3d_sd%"] = float(S.groupby("coin")["fwd"].std().mean()*100)
    return out
