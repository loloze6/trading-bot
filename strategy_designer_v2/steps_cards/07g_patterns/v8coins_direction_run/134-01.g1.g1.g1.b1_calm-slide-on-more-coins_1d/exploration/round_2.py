def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        g = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                g.append(c[i + H] / c[i] - 1)
        coinmean[coin] = np.mean(g)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=20).std()
            z2 = (r / sd).shift(2)
            slide = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
            fwd = c.shift(-H) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": ts.dt.floor("D"), "year": ts.dt.year,
                               "z2": z2, "slide": slide, "fwd": fwd,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            df["ex"] = df["fwd"] - coinmean[coin]
            df["cell"] = df["pos"] // H
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A = A[(A["trend"] != "unknown") & (A["agit"] != "unknown")]
    A["reg"] = A["trend"] + " " + A["agit"]

    def summ(d, sign=-1.0):
        d = d.dropna(subset=["ex", "slide"])
        d = d.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
        if len(d) < 3:
            return pd.Series({"cases": len(d), "mean": np.nan, "t": np.nan, "slope": np.nan})
        v = sign * d["ex"]
        g = (v - v.mean()).groupby(d["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / len(v)
        x = -d["slide"]
        sl = np.polyfit(x, v, 1)[0] if x.std() > 0 else np.nan
        return pd.Series({"cases": len(v), "days": d["day"].nunique(), "mean": v.mean(), "t": v.mean() / se, "slope": sl})

    out = {}
    A["sb"] = pd.cut(A["slide"], [-99, -2, -1.5, -1, -0.5, 0, 0.5, 1, 99])
    for ag in ["calm", "agitated"]:
        out[f"{ag}: 2d slide bin -> short excess 10d (all, gridded)"] = A[A["agit"] == ag].groupby("sb", observed=True).apply(summ)
    S = A[(A["slide"] <= -1) & (A["z2"] > -2)]
    out["no sharp fall slide<=-1: calm by trend"] = S[S["agit"] == "calm"].groupby("trend").apply(summ)
    out["no sharp fall slide<=-1: calm by year"] = S[S["agit"] == "calm"].groupby("year").apply(summ)
    out["no sharp fall slide<=-1: calm by coin"] = S[S["agit"] == "calm"].groupby("coin").apply(summ)
    out["slide<=-1 any: agitated by year"] = A[(A["slide"] <= -1) & (A["agit"] == "agitated")].groupby("year").apply(summ)
    out["slide<=-1 any: agitated by trend"] = A[(A["slide"] <= -1) & (A["agit"] == "agitated")].groupby("trend").apply(summ)
    F = A[(A["z2"] <= -2) & (A["slide"] < 0) & (A["agit"] == "calm")]
    out["sharp fall + slide calm by year"] = F.groupby("year").apply(summ)
    return out
