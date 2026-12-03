import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "fwd": c.shift(-H) / c - 1,
                "depth": np.log(c / c.shift(30)) / (sd20 * np.sqrt(30)),
                "ret5z": (c / c.shift(5) - 1) / (sd20 * np.sqrt(5)),
                "r1z": r1 / sd20,
                "rng": (hi - lo) / c / sd20,
                "body": (c - o) / (hi - lo).replace(0, np.nan),
                "tr60": c / c.shift(60) - 1,
                "agit": r1.rolling(30).std() / r1.rolling(60).std(),
                "wd": ts.dt.weekday, "year": ts.dt.year, "day": ts.dt.floor("D"),
            })
            df["grid"] = df["pos"] % H == 0
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = A[A.grid].groupby("coin")["fwd"].mean()
    A["ex"] = A["fwd"] - A["coin"].map(drift)
    G = A[A.grid].dropna(subset=["ex"]).copy()
    out = {}

    def dayt(g, col):
        # slope of ex on col, t with day-clustered via per-day summed products
        g = g.dropna(subset=[col, "ex"])
        x = g[col] - g[col].mean(); y = g["ex"]
        beta = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - beta * x
        s = (x * e).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (x * x).sum()
        return beta, beta / se, len(g), g["day"].nunique()

    res = {}
    for col in ["depth", "ret5z", "r1z", "rng", "body"]:
        b, t, n, d = dayt(G, col)
        res[col] = {"slope%": 100 * b, "t_day": t, "n": n, "days": d}
    out["slopes_all"] = pd.DataFrame(res).T

    # depth slope by window (sign consistency)
    ws = []
    for w, g in G.groupby("w"):
        g2 = g.dropna(subset=["depth"])
        if len(g2) > 20:
            b, t, n, d = dayt(g2, "depth")
            ws.append({"w": w, "slope%": 100 * b, "t": t, "n": n})
    W = pd.DataFrame(ws).set_index("w")
    out["depth_slope_by_window"] = W
    out["depth_windows_positive_share"] = float((W["slope%"] > 0).mean())

    # depth slope by trend group and agitation proxy
    G["trend"] = np.where(G.tr60 > 0.10, "rising", np.where(G.tr60 < -0.10, "falling", "choppy"))
    G["ag"] = np.where(G.agit > 1, "agitated", "calm")
    G.loc[G.tr60.isna(), "trend"] = "na"
    tr = []
    for (a, bb), g in G.groupby(["trend", "ag"]):
        if g["depth"].notna().sum() > 40:
            b, t, n, d = dayt(g, "depth")
            tr.append({"trend": a, "ag": bb, "slope%": 100 * b, "t": t, "n": n, "mean_ex%": 100 * g.ex.mean()})
    out["depth_slope_by_profile"] = pd.DataFrame(tr)

    # wide range: by body sign within top quintile of rng
    q = G["rng"].quantile(0.8)
    Wd = G[G.rng >= q].copy()
    Wd["bodybin"] = pd.cut(Wd["body"], [-1.01, -0.5, 0, 0.5, 1.01])
    out["wide_range_by_body"] = Wd.groupby("bodybin", observed=True)["ex"].agg(
        n="count", mean=lambda x: 100 * x.mean(), t=lambda x: x.mean() / (x.std() / np.sqrt(len(x))))
    b, t, n, d = dayt(G.assign(rb=G.rng * G.body.abs()), "rng")
    # rng slope only within body>0 vs <0
    for side, g in [("up_body", G[G.body > 0]), ("down_body", G[G.body < 0])]:
        b, t, n, d = dayt(g, "rng")
        out["rng_slope_" + side] = f"slope% {100*b:.3f} t_day {t:.2f} n {n}"

    # Sunday by year
    S = G[G.wd == 6]
    out["sunday_by_year"] = S.groupby("year")["ex"].agg(n="count", mean=lambda x: 100 * x.mean())
    # 5day z (1,2] by year
    F = G[(G.ret5z > 1) & (G.ret5z <= 2)]
    out["5dz_1to2_by_year"] = F.groupby("year")["ex"].agg(n="count", mean=lambda x: 100 * x.mean())
    return out
