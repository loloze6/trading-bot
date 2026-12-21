import numpy as np, pandas as pd

def explore(data):
    out = {}
    cs = []; base = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].values
            f = np.r_[c[3:] / c[:-3] - 1, [np.nan] * 3]
            allr.append(f[::3])
        allr = np.concatenate(allr); drift = np.nanmean(allr); usual = np.nanstd(allr)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            fwd = np.r_[c[3:] / c[:-3] - 1, [np.nan] * 3]
            fwd1 = np.r_[c[1:] / c[:-1] - 1, [np.nan]]
            fwd6 = np.r_[c[6:] / c[:-6] - 1, [np.nan] * 6]
            hi6 = b["high"].shift(1).rolling(6).max()
            vr = b["volume"] / b["volume"].shift(1).rolling(30).mean()
            ret30 = b["close"] / b["close"].shift(180) - 1
            lr = np.log(b["close"]).diff()
            vol5 = lr.rolling(30).std()
            vol60 = lr.rolling(360).std()
            hr = pd.to_datetime(b["timestamp"]).dt.hour
            sig = (b["forecast"] > 0) & (b["forecast"].shift(1).fillna(0) <= 0)
            cond = (hr.between(4, 12)) & (b["close"] > hi6) & (vr > 1)
            df = pd.DataFrame({"cell": np.arange(len(b)) // 3, "sig": sig, "cond": cond,
                               "ex": fwd - drift, "z": (fwd - drift) / usual, "f1": fwd1, "f6": fwd6 - 2 * drift,
                               "trend": b.regime_trend, "agit": b.regime_agitation,
                               "depth": b["close"] / hi6 - 1, "vr": vr, "ret30": ret30,
                               "vratio": vol5 / vol60, "fc": b["forecast"], "hr": hr,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"), "coin": coin, "w": w,
                               "y": pd.to_datetime(b["timestamp"]).dt.year})
            cs.append(df[df.sig].groupby("cell").head(1))
            base.append(df.iloc[::3])
    C = pd.concat(cs).dropna(subset=["ex"]); B = pd.concat(base).dropna(subset=["ex"])
    def tday(x, col="ex"):
        n = len(x); m = x[col].mean()
        dev = (x[col] - m).groupby(x.day).sum(); G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / n if G > 1 else np.nan
        return pd.Series({"n": n, "days": G, "mean%": m * 100, "t": m / se if se else np.nan,
                          "sd%": x[col].std() * 100, "p05%": x[col].quantile(0.05) * 100,
                          "share<0": (x[col] < 0).mean()})
    C["r30q"] = pd.qcut(C.ret30, 4, labels=False)
    qs = C.ret30.quantile([0.25, 0.5, 0.75]).values
    B["r30q"] = np.digitize(B.ret30, qs); B.loc[B.ret30.isna(), "r30q"] = np.nan
    out["cases by 30d ret q"] = C.groupby("r30q").apply(tday)
    out["base grid by 30d ret q (no signal)"] = B.groupby("r30q").apply(tday)
    C["vq"] = pd.qcut(C.vratio, 4, labels=False)
    out["cases by short/long vol ratio q"] = C.groupby("vq").apply(tday)
    C["vrq"] = pd.qcut(C.vr, 4, labels=False)
    out["cases by volume q"] = C.groupby("vrq").apply(tday)
    out["cases 6-bar horizon"] = tday(C, "f6")
    out["cases 6-bar by volume q"] = C.groupby("vrq").apply(lambda x: tday(x, "f6"))
    C["first_down"] = C.f1 < -0.01
    out["cases by first-bar fall >1%"] = C.groupby("first_down").apply(tday)
    out["cases by year"] = C.groupby("y").apply(tday)
    out["cases by coin"] = C.groupby("coin").apply(tday)
    out["cases by trend x agit"] = C.groupby([C.trend, C.agit]).apply(tday)
    return out
