import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    def build(H):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c, h, l = b["close"], b["high"], b["low"]
                r1 = c / c.shift(1) - 1
                sd20 = r1.rolling(20, min_periods=15).std()
                rng = (h - l) / c
                f = pd.DataFrame({
                    "coin": coin, "win": w,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                    "rr": rng / rng.rolling(20, min_periods=15).mean() - 1,
                    "z1": r1 / sd20,
                    "dhi20": (c / h.rolling(20, min_periods=15).max() - 1) / sd20,
                    "dhi10": (c / h.rolling(10, min_periods=8).max() - 1) / sd20,
                    "clv": (c - l) / (h - l).replace(0, np.nan),
                    "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                    "fwd": c.shift(-H) / c - 1,
                })
                f["wideup"] = f["rr"].clip(lower=0) * (2 * f["clv"] - 1)
                rows.append(f.iloc[::H])
        A = pd.concat(rows, ignore_index=True)
        A = A[A["fwd"].notna()]
        A["usual"] = A.groupby("coin")["fwd"].transform("std")
        A["exc"] = (A["fwd"] - A.groupby("coin")["fwd"].transform("mean")) / A["usual"]
        return A[A["reg"]].copy()

    def cl_t(df, x):
        d = df[[x, "exc", "day", "coin", "win"]].dropna()
        X = d[x] - d[x].mean(); y = d["exc"] - d["exc"].mean()
        b = (X * y).sum() / (X * X).sum()
        e = y - b * X
        s = (X * e).groupby(d["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return b, b / se, len(d), G

    res = []
    for H in [1, 3, 5, 10]:
        R = build(H)
        for x in ["rr", "z1", "dhi20", "dhi10", "clv", "wideup"]:
            b, t, n, G = cl_t(R, x)
            # window halves and coin signs
            wn = R["win"].str[1:].astype(int)
            _, t1, _, _ = cl_t(R[wn <= 9], x)
            _, t2, _, _ = cl_t(R[wn > 9], x)
            sg = []
            for cn, g in R.groupby("coin"):
                if g[x].notna().sum() > 20:
                    sg.append(np.sign(cl_t(g, x)[0]))
            res.append({"H": H, "x": x, "slope": b, "t": t, "n": n, "days": G,
                        "t_w1-9": t1, "t_w10-18": t2,
                        "coins_pos": int(np.sum(np.array(sg) > 0)), "coins": len(sg)})
    out["slopes"] = pd.DataFrame(res)

    # book: largest gains/losses days, regime days
    rows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            rows.append(d.assign(coin=coin, win=w))
    D = pd.concat(rows)
    bk = D.groupby("day")["book_return"].mean().dropna()
    out["book_days"] = len(bk)
    q = bk.quantile([0.02, 0.98])
    out["book_top2pct_sum_share"] = bk[bk >= q.iloc[1]].sum() / bk.sum()
    out["book_bottom2pct_sum_share"] = bk[bk <= q.iloc[0]].sum() / bk.sum()
    return out
