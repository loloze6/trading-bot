import numpy as np, pandas as pd

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (1, 2, 3):
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "z1": r1 / mabs,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "alloc": b["postRebalance_current_allocation"],
            })
            for h in (1, 2, 3):
                fr = c.shift(-h) / c - 1
                d[f"x{h}"] = fr - drift[h]
                d[f"g{h}"] = (d["pos"] % h == 0) & fr.notna()
            # next-day 2nd and 3rd day returns (day 2..3 after signal)
            d["x23"] = c.shift(-3) / c.shift(-1) - 1 - 2 * drift[1]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["reg"]].copy()
    R["day"] = R["ts"].dt.floor("D")

    def ct(s, y):
        s = s.dropna(subset=[y])
        g = s.groupby("day")[y].apply(lambda v: (v - s[y].mean()).sum())
        se = np.sqrt((g ** 2).sum()) / len(s)
        return s[y].mean(), s[y].mean() / se, len(s), s["day"].nunique()

    s1 = R[R["g1"]].dropna(subset=["z1", "x1"]).copy()
    s1["dec"] = pd.qcut(s1["z1"].rank(method="first"), 10, labels=False)
    rows2 = []
    for k, g in s1.groupby("dec"):
        m, t, n, nd = ct(g, "x1")
        m23, t23, _, _ = ct(g, "x23")
        rows2.append([k, g["z1"].min(), g["z1"].max(), m, t, n, m23, t23])
    out["z1 deciles h1 (day-clustered) and days 2-3"] = pd.DataFrame(rows2, columns=["dec", "lo", "hi", "x1", "t1", "n", "x23", "t23"]).round(4)

    fall = s1[s1["z1"] < 0].copy()
    fall["mag"] = -fall["z1"]
    # graded slope on falls only, by-day clustered
    X = fall["mag"] - fall["mag"].mean(); y = fall["x1"]
    beta = (X * y).sum() / (X ** 2).sum()
    res = y - y.mean() - beta * X
    g = (res * X).groupby(fall["day"]).sum()
    se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
    out["falls: slope x1 on fall size"] = f"beta {beta:.5f} t {beta/se:.2f} n {len(fall)} days {fall['day'].nunique()}"
    # same with log magnitude
    X = np.log1p(fall["mag"]); X = X - X.mean()
    beta = (X * y).sum() / (X ** 2).sum()
    res = y - y.mean() - beta * X
    g = (res * X).groupby(fall["day"]).sum()
    se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
    out["falls: slope x1 on log1p fall size"] = f"beta {beta:.5f} t {beta/se:.2f}"
    # two-variable on falls: size and clv
    ff = fall.dropna(subset=["clv"])
    A = np.column_stack([np.ones(len(ff)), ff["mag"], ff["clv"]])
    b_, *_ = np.linalg.lstsq(A, ff["x1"].values, rcond=None)
    res = ff["x1"].values - A @ b_
    bread = np.linalg.inv(A.T @ A)
    sc = pd.DataFrame(A * res[:, None]).groupby(ff["day"].values).sum().values
    V = bread @ (sc.T @ sc) @ bread
    out["falls: x1 ~ size + clv"] = pd.DataFrame({"coef": b_, "t": b_ / np.sqrt(np.diag(V))}, index=["c", "size", "clv"]).round(4)

    top = s1[s1["dec"] <= 1]
    out["deepest 20% by coin"] = top.groupby("coin")["x1"].agg(["mean", "size"]).round(4)
    top = top.copy(); top["yr"] = top["ts"].dt.year
    out["deepest 20% by year"] = top.groupby("yr")["x1"].agg(["mean", "size"]).round(4)
    wn = top["win"].str[1:].astype(int)
    out["deepest 20% by window half"] = top.groupby(wn <= 12)["x1"].agg(["mean", "size"]).round(4)
    # h2 and h3 of deepest quintile on their grids
    for h in (2, 3):
        s = R[R[f"g{h}"]].dropna(subset=["z1", f"x{h}"]).copy()
        q = s["z1"] <= s["z1"].quantile(0.2)
        m, t, n, nd = ct(s[q], f"x{h}")
        out[f"deepest 20% h{h}"] = f"mean {m:.4f} t {t:.2f} n {n}"
    # book: position held after deep fall vs others, next-day coin return
    s1["held"] = s1["alloc"] > 0
    out["held share by z1 decile"] = s1.groupby("dec")["held"].mean().round(3)
    return out
