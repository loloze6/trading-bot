def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    mean1 = {}
    for coin, ws in data["bars"].items():
        v = []
        for w, b in ws.items():
            c = b["close"].values.astype(float)
            v.extend(list(c[1:] / c[:-1] - 1))
        mean1[coin] = np.mean(v)
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float); n = len(c)
            rng = (b["high"] - b["low"]).astype(float)
            clv = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            f1 = np.full(n, np.nan); f1[:-1] = c[1:] / c[:-1] - 1
            f2 = np.full(n, np.nan); f2[:-2] = c[2:] / c[:-2] - 1
            r_prev = b["close"].pct_change()
            vol = r_prev.rolling(60, min_periods=20).std().shift(1)
            d = pd.DataFrame({"coin": coin, "w": w, "clv": clv, "fc": b["forecast"],
                              "rp": r_prev, "z": r_prev / vol, "wid": rng / b["close"] / vol,
                              "x1": f1 - mean1[coin], "ts": pd.to_datetime(b["timestamp"]),
                              "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    F = D[D["fa"]].dropna(subset=["clv", "x1", "z"]).copy()
    out = {}
    def clus(x, y):
        s = stats.linregress(x, y)
        res = y - (s.intercept + s.slope * x)
        xc = x - x.mean()
        g = pd.DataFrame({"d": F.loc[x.index, "day"], "u": xc * res}).groupby("d")["u"].sum()
        se = np.sqrt((g ** 2).sum()) / (xc ** 2).sum()
        return {"slope": s.slope, "t_ols": s.slope / s.stderr, "t_day": s.slope / se, "n": len(x), "days": g.size}
    F["low"] = 0.5 - F["clv"]
    F["fall"] = (-F["z"]).clip(lower=0)
    F["fall_low"] = F["fall"] * (1 - F["clv"])
    out["slopes x1 (FA, explore)"] = pd.DataFrame({
        "recorded forecast": clus(F["fc"], F["x1"]),
        "lowness 0.5-clv": clus(F["low"], F["x1"]),
        "fall z (clipped)": clus(F["fall"], F["x1"]),
        "raw z": clus(F["z"], F["x1"]),
        "fall x (1-clv)": clus(F["fall_low"], F["x1"]),
    }).T
    out["corr forecast vs clv"] = float(np.corrcoef(F["fc"], F["clv"])[0, 1])
    out["share fc>0 with clv>=0.5"] = float(((F["fc"] > 0) & (F["clv"] >= 0.5)).mean())
    F["zq"] = pd.qcut(F["z"], 5)
    out["FA z quintile x1"] = F.groupby("zq")["x1"].agg(n="count", mean_pct=lambda s: 100 * s.mean(),
                                                         t=lambda s: s.mean() / s.std() * np.sqrt(len(s)))
    F["fl"] = pd.qcut(F["fall_low"].rank(method="first"), 4, labels=["a0", "a1", "a2", "a3top"])
    out["FA fall x (1-clv) quartile x1"] = F.groupby("fl")["x1"].agg(n="count", mean_pct=lambda s: 100 * s.mean(),
                                                         t=lambda s: s.mean() / s.std() * np.sqrt(len(s)))
    out["FA by window: corr fall_low, corr low"] = F.groupby("w").apply(lambda g: pd.Series({
        "n": len(g), "corr_fall_low": np.corrcoef(g["fall_low"], g["x1"])[0, 1] if len(g) > 5 else np.nan,
        "corr_low": np.corrcoef(g["low"], g["x1"])[0, 1] if len(g) > 5 else np.nan,
        "corr_fall": np.corrcoef(g["fall"], g["x1"])[0, 1] if len(g) > 5 else np.nan}))
    out["FA by coin corr fall"] = F.groupby("coin").apply(lambda g: pd.Series({
        "n": len(g), "corr_fall": np.corrcoef(g["fall"], g["x1"])[0, 1],
        "corr_fall_low": np.corrcoef(g["fall_low"], g["x1"])[0, 1]}))
    return out
