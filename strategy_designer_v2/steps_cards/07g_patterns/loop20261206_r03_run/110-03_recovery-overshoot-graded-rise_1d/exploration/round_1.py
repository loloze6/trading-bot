def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        coin_rows = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            scaled = r1 / sd20
            minsc5 = scaled.rolling(5).min()
            # fall day position & recovery vs close before the largest fall in last 5 days
            rec = pd.Series(np.nan, index=b.index)
            fallpct = pd.Series(np.nan, index=b.index)
            for i in range(6, len(b)):
                win = r1.iloc[i-4:i+1]
                j = win.idxmin()
                pre = c.iloc[j-1]
                rec.iloc[i] = c.iloc[i] / pre - 1
                fallpct.iloc[i] = r1.iloc[j]
            ret5 = c / c.shift(5) - 1
            ret20 = c / c.shift(20) - 1
            dhi20 = c / c.rolling(20).max() - 1
            vol_rel = sd20 / r1.rolling(120, min_periods=60).std()
            hl = (b["high"] - b["low"]) / c
            clv = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            fwd = c.shift(-H) / c - 1
            pos = np.arange(len(b))
            grid = pos % H == 0
            df = pd.DataFrame({"coin": coin, "win": w, "ts": b["timestamp"].astype(str),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fwd": fwd, "minsc5": minsc5, "rec": rec, "fallpct": fallpct, "ret5": ret5,
                "ret20": ret20, "dhi20": dhi20, "vol_rel": vol_rel, "r1": r1, "sc1": scaled,
                "hl": hl, "clv": clv})
            df = df[grid & df["fwd"].notna()]
            coin_rows.append(df)
        cd = pd.concat(coin_rows)
        cd["ex"] = cd["fwd"] - cd["fwd"].mean()
        cd["usual"] = cd["fwd"].std()
        rows.append(cd)
    A = pd.concat(rows)
    R = A[A["ra"]].copy()
    out = {"n grid cases all": len(A), "n rising agitated": len(R),
           "RA days": R["ts"].nunique(), "RA mean excess": R["ex"].mean()}
    def tday(s, ts):
        d = pd.DataFrame({"s": s, "ts": ts}).dropna().groupby("ts")["s"].sum()
        n = len(d)
        if n < 3: return np.nan
        return d.sum() / np.sqrt((d**2).sum() * n / (n-1)) if (d**2).sum() > 0 else np.nan
    res = []
    for f in ["minsc5", "rec", "ret5", "ret20", "dhi20", "vol_rel", "sc1", "hl", "clv", "fallpct"]:
        s = R[[f, "ex", "ts"]].dropna()
        try:
            q = pd.qcut(s[f], 5, labels=False, duplicates="drop")
        except Exception:
            continue
        for k in sorted(q.unique()):
            g = s[q == k]
            res.append({"feat": f, "q": k, "lo": g[f].min(), "hi": g[f].max(), "n": len(g),
                        "days": g["ts"].nunique(), "mean_ex": g["ex"].mean(),
                        "t": tday(g["ex"] - 0, g["ts"])})
        rho, p = stats.spearmanr(s[f], s["ex"])
        res.append({"feat": f, "q": "rho", "lo": rho, "hi": p, "n": len(s)})
    out["RA quintiles"] = pd.DataFrame(res).iloc[:40]
    out["RA quintiles 2"] = pd.DataFrame(res).iloc[40:]
    # brief situation: sharp fall (minsc5<=-2) in RA, by recovery
    S = R[R["minsc5"] <= -1.5].copy()
    S["recg"] = pd.cut(S["rec"], [-1, -0.05, 0, 0.05, 1])
    out["RA sharp fall by recovery"] = S.groupby("recg").agg(n=("ex", "size"), days=("ts", "nunique"), mean_ex=("ex", "mean"))
    out["RA by weekday"] = R.groupby("wd").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    out["RA by window"] = R.groupby("win").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    return out
