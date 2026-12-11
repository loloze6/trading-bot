import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h_ = b["high"].astype(float); l_ = b["low"].astype(float); o_ = b["open"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            vol90 = r1.rolling(90, min_periods=60).std()
            hi20 = c.rolling(20, min_periods=10).max()
            lo20 = c.rolling(20, min_periods=10).min()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "slip": (c / hi20 - 1) / vol30,
                "ret5": (c / c.shift(5) - 1) / (vol30 * np.sqrt(5)),
                "ret20": (c / c.shift(20) - 1) / (vol30 * np.sqrt(20)),
                "ret1": r1 / vol30,
                "volratio": vol30 / vol90,
                "rangepos": (c - lo20) / (hi20 - lo20),
                "clv": ((c - l_) - (h_ - c)) / (h_ - l_),
                "width": (h_ - l_) / c / vol30,
                "volchg": b["volume"].astype(float) / b["volume"].astype(float).rolling(20, min_periods=10).mean(),
                "dow": pd.to_datetime(b["timestamp"]).dt.dayofweek,
            })
            for h in (5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # drift over all windows per coin per horizon (non-overlapping, all bars)
    for h in (5, 10, 20):
        d = A[A[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(d)
    R = A[A["rc"]]
    feats = ["slip", "ret5", "ret20", "ret1", "volratio", "rangepos", "clv", "width", "volchg"]
    res = []
    for h in (5, 10, 20):
        S = R[R[f"g{h}"]]
        for f in feats:
            s = S[[f, f"x{h}"]].dropna()
            if len(s) < 20: continue
            rho, p = stats.spearmanr(s[f], s[f"x{h}"])
            q = pd.qcut(s[f].rank(method="first"), 3, labels=False)
            lo = s[f"x{h}"][q == 0]; hi = s[f"x{h}"][q == 2]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append({"h": h, "feat": f, "n": len(s), "rho": round(rho, 3), "p": round(p, 3),
                        "top3_mean": round(hi.mean(), 4), "bot3_mean": round(lo.mean(), 4), "t_top_minus_bot": round(t, 2)})
    out["features_vs_excess_rc"] = pd.DataFrame(res)
    # unconditional rc forward excess
    rr = []
    for h in (5, 10, 20):
        S = R[R[f"g{h}"]][f"x{h}"].dropna()
        rr.append({"h": h, "n": len(S), "mean_excess": S.mean(), "t": S.mean() / S.std() * np.sqrt(len(S)),
                   "mean_raw": R[R[f"g{h}"]][f"f{h}"].mean()})
    out["rc_baseline"] = pd.DataFrame(rr)
    # by year (h=10)
    S = R[R["g10"]].copy()
    out["rc_count_by_coin"] = R.groupby("coin").size()
    # weekday daily
    S1 = R[["dow", "f5"]].copy()
    d1 = R.copy(); d1["n1"] = A.loc[R.index, "f5"]
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; dd.append(d)
    D = pd.concat(dd, ignore_index=True)
    D["dow"] = pd.to_datetime(D["day"]).dt.dayofweek
    nz = D[D["book_return"].abs() > 0]
    out["book_by_window"] = nz.groupby("win")["book_return"].agg(["count", "mean"])
    out["book_coin_ret_on_active"] = nz.groupby("coin")[["book_return", "coin_return"]].mean()
    return out
