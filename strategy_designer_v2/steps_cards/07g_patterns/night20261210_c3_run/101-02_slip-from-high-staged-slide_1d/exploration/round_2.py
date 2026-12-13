import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            hi20 = c.rolling(20, min_periods=10).max()
            df = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "slip": (c / hi20 - 1) / vol30,
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            for h in (1, 2, 3, 5, 7, 10, 15, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["f5_20"] = c.shift(-20) / c.shift(-5) - 1
            for h in (5, 10, 20):
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    R = A[A["rc"]].copy()
    # slip quintiles, raw and excess, h=5 and 10 grid
    for h in (5, 10, 20):
        d = A[A[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        S = R[R[f"g{h}"]].dropna(subset=["slip", f"f{h}"]).copy()
        S["x"] = S[f"f{h}"] - S["coin"].map(d)
        S["q"] = pd.qcut(S["slip"].rank(method="first"), 4, labels=False)
        g = S.groupby("q").agg(n=("x", "size"), slip_mean=("slip", "mean"), raw=(f"f{h}", "mean"),
                               excess=("x", "mean"), share_down=(f"f{h}", lambda v: (v < 0).mean()))
        g["t_raw"] = S.groupby("q")[f"f{h}"].apply(lambda v: v.mean() / v.std() * np.sqrt(len(v)))
        out[f"slip_quartiles_h{h}"] = g.round(4)
    # path of deep slips (bottom quartile on all rc bars) vs rest, daily-cluster style: mean over all rc bars
    q = R["slip"].quantile(0.25)
    path = []
    for h in (1, 2, 3, 5, 7, 10, 15, 20):
        a = R[R["slip"] <= q][f"f{h}"].dropna(); b_ = R[R["slip"] > q][f"f{h}"].dropna()
        path.append({"h": h, "deep_mean": a.mean(), "rest_mean": b_.mean(), "n_deep": len(a)})
    out["path_deep_vs_rest_overlapping"] = pd.DataFrame(path).round(4)
    # stability: h=10 grid, spearman by window half and by coin
    S = R[R["g10"]].dropna(subset=["slip", "f10"])
    S = S.assign(half=np.where(S["wn"] <= 9, "w1-9", "w10-18"))
    st = []
    for k, grp in list(S.groupby("half")) + list(S.groupby("coin")):
        if len(grp) >= 10:
            rho, p = stats.spearmanr(grp["slip"], grp["f10"])
            st.append({"grp": k, "n": len(grp), "rho": round(rho, 3), "p": round(p, 3)})
    out["stability_h10"] = pd.DataFrame(st)
    # 5-to-20 vs 0-to-5
    S = R[R["g20"]].dropna(subset=["slip", "f5", "f5_20"])
    out["split_0_5_vs_5_20"] = pd.DataFrame({
        "rho_0_5": [stats.spearmanr(S["slip"], S["f5"])[0]],
        "rho_5_20": [stats.spearmanr(S["slip"], S["f5_20"])[0]], "n": [len(S)]}).round(3)
    # book position vs slip: correlation of forecast with raw slip
    Rb = R.dropna(subset=["slip"])
    Rb["sq"] = pd.qcut(Rb["slip"].rank(method="first"), 4, labels=False)
    out["book_by_slip_quartile"] = Rb.groupby("sq").agg(slip=("slip", "mean"), fc=("fc", "mean"),
        alloc=("alloc", "mean"), pnl=("f1", lambda v: np.nan)).drop(columns="pnl")
    Rb["pnl"] = Rb["alloc"] * Rb["f1"]
    out["book_pnl_by_slip_quartile"] = Rb.groupby("sq")["pnl"].agg(["count", "mean"])
    return out
