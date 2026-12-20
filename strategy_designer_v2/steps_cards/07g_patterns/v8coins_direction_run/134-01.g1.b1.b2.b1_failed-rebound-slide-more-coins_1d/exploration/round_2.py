def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            z1 = r1 / sd20
            r2 = c / c.shift(2) - 1
            ma2 = r2.abs().rolling(20).mean()
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "ts": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                              "fall2ago": z1.shift(2), "rec": r2 / ma2,
                              "f20": c.shift(-20) / c - 1, "f10": c.shift(-10) / c - 1})
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A["reg"] = A["trend"] + " " + A["agit"]
    g = A[A.pos % 20 == 0]
    drift = g.groupby("coin")["f20"].mean()
    A["x20"] = A["f20"] - A["coin"].map(drift)
    g10 = A[A.pos % 10 == 0]
    A["x10"] = A["f10"] - A["coin"].map(g10.groupby("coin")["f10"].mean())
    A["cell"] = A["pos"] // 20
    out = {}

    def ct(e, col="x20"):
        e = e.dropna(subset=[col])
        if len(e) < 3:
            return pd.Series({"n": len(e), "days": e["ts"].nunique(), "mean": np.nan, "t_day": np.nan})
        m = e[col].mean()
        dev = (e[col] - m).groupby(e["ts"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(e)
        return pd.Series({"n": len(e), "days": G, "mean": m, "t_day": m / se if se > 0 else np.nan})

    for thr in [-2.0, -1.5]:
        ev = A[A.fall2ago <= thr].drop_duplicates(["coin", "w", "cell"]).copy()
        out[f"fall<= {thr}: x20 by agitation"] = ev.groupby("agit").apply(ct)
        cal = ev[ev.agit == "calm"].copy()
        cal["recb"] = pd.cut(cal["rec"], [-np.inf, -1, 0, 1, np.inf])
        out[f"fall<= {thr} calm: x20 by recovery"] = cal.groupby("recb").apply(ct)
        out[f"fall<= {thr} calm, rec<=0: x20 by trend"] = cal[cal.rec <= 0].groupby("trend").apply(ct)
        out[f"fall<= {thr} calm, rec<=0: x10"] = ct(cal[cal.rec <= 0], "x10")
        out[f"fall<= {thr} calm, rec<=0 corr(rec,x20)"] = float(cal[cal.rec <= 0][["rec", "x20"]].corr().iloc[0, 1])
        out[f"fall<= {thr} calm all: corr(rec,x20)"] = float(cal[["rec", "x20"]].corr().iloc[0, 1])
        out[f"fall<= {thr} calm, rec<=0: by window-group"] = cal[cal.rec <= 0].assign(
            wg=lambda x: pd.cut(x["w"].str[1:].astype(int), [0, 9, 13, 18])).groupby("wg").apply(ct)
    # calm baseline, non-overlapping grid, day-clustered
    out["grid x20 by agitation"] = g.assign(x20=g["f20"] - g["coin"].map(drift)).groupby(A.loc[g.index, "agit"]).apply(ct)
    # fall-size grading in calm, no recovery condition
    ev = A[(A.fall2ago <= -1) & (A.agit == "calm")].drop_duplicates(["coin", "w", "cell"]).copy()
    ev["fb"] = pd.cut(ev["fall2ago"], [-np.inf, -2.5, -2, -1.5, -1])
    out["calm: x20 by fall size (2d ago)"] = ev.groupby("fb").apply(ct)
    return out
