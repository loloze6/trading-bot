import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            df = pd.DataFrame({"coin": coin, "win": w,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "ret1": r1, "ret1z": r1 / sd20, "ret2z": (c / c.shift(2) - 1) / (sd20 * np.sqrt(2)),
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "pos": np.arange(len(b))})
            for h in [1, 2, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in [1, 2, 3, 5, 10]:
        grid = A.pos % h == 0
        drift = A[grid].groupby("coin")[f"f{h}"].mean()
        ex = A[f"f{h}"] - A["coin"].map(drift)
        for f in ["ret1z", "ret2z", "clv"]:
            G = A[grid & A.rc & ex.notna() & A[f].notna()].copy()
            G["ex"] = ex[G.index]
            q = pd.qcut(G[f], 4, labels=False, duplicates="drop")
            lo, hi = G[q == 0].ex, G[q == q.max()].ex
            rho, p = stats.spearmanr(G[f], G.ex)
            res.append({"h": h, "feat": f, "q1": lo.mean(), "q4": hi.mean(),
                        "t_q1": stats.ttest_1samp(lo, 0).statistic,
                        "t_q4_q1": stats.ttest_ind(hi, lo, equal_var=False).statistic,
                        "rho": rho, "p": p, "n": len(G)})
    out["horizons"] = pd.DataFrame(res)
    # per coin / per year for ret1z, h=5
    grid = A.pos % 5 == 0
    drift = A[grid].groupby("coin")["f5"].mean()
    G = A[grid & A.rc].copy(); G["ex"] = G.f5 - G.coin.map(drift); G = G.dropna(subset=["ex", "ret1z"])
    G["neg"] = G.ret1z < 0
    out["ret1_sign_by_coin"] = G.groupby(["coin", "neg"])["ex"].agg(["mean", "count"]).unstack()
    out["ret1_sign_by_win"] = G.groupby(["win", "neg"])["ex"].agg(["mean", "count"]).unstack()
    # book: short position earnings by prior day return sign
    A["gain"] = -A["alloc"].clip(upper=0).abs() * A["f1"]
    S = A[A.rc & (A.alloc < 0)].dropna(subset=["f1", "ret1z"])
    out["short_gain_by_ret1_sign"] = S.groupby(S.ret1z < 0)["gain"].agg(["mean", "count"])
    out["all_rc_f1_by_ret1q"] = A[A.rc].dropna(subset=["f1","ret1z"]).groupby(pd.qcut(A[A.rc].dropna(subset=["f1","ret1z"]).ret1z, 5, labels=False))["f1"].agg(["mean","count"])
    return out
