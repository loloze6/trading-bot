def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        grid_rets = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(20, min_periods=15).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z1": r1 / vol,
                "zfall": (r1 / vol).shift(2),
                "slide": c / c.shift(2) - 1,
                "slide_z": (c / c.shift(2) - 1) / vol.shift(2),
                "r5": c / c.shift(5) - 1,
                "vol": vol,
                "fwd1": c.shift(-1) / c - 1,
                "fwd10": c.shift(-H) / c - 1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "fc": b["forecast"].astype(float).values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
            })
            df["cell"] = df["pos"] // H
            grid_rets += list(df.loc[df["pos"] % H == 0, "fwd10"].dropna())
            rows.append(df)
        drift[coin] = np.mean(grid_rets) if grid_rets else np.nan
    A = pd.concat(rows, ignore_index=True)
    A["adj10"] = A["fwd10"] - A["coin"].map(drift)
    A["reg"] = A["trend"].astype(str) + " " + A["agit"].astype(str)

    def first_in_cell(mask):
        e = A[mask & A["fwd10"].notna()]
        return e.groupby(["coin", "win", "cell"]).head(1)

    def summ(e, col="adj10", sign=1):
        x = sign * e[col].dropna()
        n = len(x)
        if n < 3:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n))})

    out = {}
    out["drift10 %"] = pd.Series(drift) * 100

    # A: in falling calm, failed rebounds after any fall: graded by fall sharpness and by slide depth (short sign)
    fc = (A["reg"] == "falling calm")
    m = fc & (A["zfall"] < 0) & (A["slide"] < 0)
    e = first_in_cell(m).copy()
    e["q_fall"] = pd.qcut(e["zfall"], 3, labels=["sharpest", "mid", "mild"])
    e["q_slide"] = pd.qcut(e["slide_z"], 3, labels=["deepest", "mid", "shallow"])
    out["FC failed rebound by fall sharpness (short adj)"] = e.groupby("q_fall").apply(lambda g: summ(g, sign=-1))
    out["FC failed rebound by slide depth (short adj)"] = e.groupby("q_slide").apply(lambda g: summ(g, sign=-1))

    # B: sharp fall (z<-1.5) then slide vs rebound, every regime (long sign adj)
    sharp = A["zfall"] < -1.5
    res = []
    for reg, g in A.groupby("reg"):
        pass
    for lab, mm in [("sharp+slide", sharp & (A["slide"] < 0)), ("sharp+rebound", sharp & (A["slide"] >= 0)),
                    ("noSharp slide", (A["zfall"] > -0.5) & (A["slide_z"] < -1.5))]:
        ee = first_in_cell(mm)
        s = ee.groupby("reg").apply(lambda g: summ(g))
        s.columns = [lab + " " + c for c in s.columns]
        res.append(s)
    out["B by regime: adj10 long-sign"] = pd.concat(res, axis=1)

    # C: large one-day moves by regime: z1 buckets -> adj10 (long sign)
    e = first_in_cell(A["z1"].notna()).copy()
    e["zb"] = pd.cut(e["z1"], [-np.inf, -2, -1, 1, 2, np.inf])
    out["C z1 bucket all regimes"] = e.groupby("zb").apply(lambda g: summ(g))
    out["C z1 bucket by regime (mean%)"] = e.groupby(["reg", "zb"]).apply(lambda g: summ(g)).unstack()["mean%"]
    out["C z1 bucket by regime (n)"] = e.groupby(["reg", "zb"]).apply(lambda g: summ(g)).unstack()["n"]

    # D: 5-day return buckets by regime -> adj10
    e["r5q"] = e.groupby("reg")["r5"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["D r5 tercile by regime (mean%,t)"] = e.groupby(["reg", "r5q"]).apply(lambda g: summ(g)).unstack()[["mean%", "t"]]

    # E: weekday next-day returns all bars and falling calm
    out["E weekday fwd1 all"] = A.groupby("wd").apply(lambda g: summ(g, "fwd1"))
    out["E weekday fwd1 falling calm"] = A[fc].groupby("wd").apply(lambda g: summ(g, "fwd1"))

    # F: volatility level in falling calm
    e2 = first_in_cell(fc).copy()
    e2["vq"] = pd.qcut(e2["vol"], 3, labels=["low", "mid", "high"])
    out["F FC vol tercile adj10 long"] = e2.groupby("vq").apply(lambda g: summ(g))

    # G: book: position days gain by coin and window
    A["pg"] = A["alloc"] * A["fwd1"]
    act = A[A["alloc"] != 0]
    out["G book bar gain by coin"] = act.groupby("coin").apply(lambda g: summ(g, "pg"))
    out["G book bar gain by window"] = act.groupby("win").apply(lambda g: summ(g, "pg"))
    return out
