def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; v = df["volume"].values
            ret1 = pd.Series(c).pct_change()
            up = (ret1 > 0).astype(float); dn = (ret1 < 0).astype(float)
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            age = np.zeros(len(df)); a = 0
            for i in range(len(df)):
                a = a + 1 if rc[i] else 0
                age[i] = a
            feats = {}
            for N in (5, 10, 20):
                vu = pd.Series(v * up).rolling(N).sum(); vd = pd.Series(v * dn).rolling(N).sum()
                feats[f"lean{N}"] = ((vu - vd) / (vu + vd)).values
                feats[f"pret{N}"] = (pd.Series(c) / pd.Series(c).shift(N) - 1).values
                cu = pd.Series(up).rolling(N).sum(); cd = pd.Series(dn).rolling(N).sum()
                feats[f"cntlean{N}"] = ((cu - cd) / (cu + cd)).values
            # volume lean beyond count lean
            for N in (5, 10, 20):
                feats[f"xlean{N}"] = feats[f"lean{N}"] - feats[f"cntlean{N}"]
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not rc[i]:
                        continue
                    r = c[i + h] / c[i] - 1
                    d = {"coin": coin, "w": w, "h": h, "ret": r, "ex": r - drift[(coin, h)],
                         "age": age[i], "year": pd.Timestamp(df["timestamp"].iloc[i]).year}
                    for k, val in feats.items():
                        d[k] = val[i]
                    rows.append(d)
    X = pd.DataFrame(rows)
    out = {}
    out["cells by h"] = X.groupby("h").agg(n=("ex", "size"), mean_ret=("ret", "mean"), mean_ex=("ex", "mean"))
    res = []
    for h in H:
        s = X[X.h == h]
        for f in ["age", "lean5", "lean10", "lean20", "cntlean10", "xlean10", "xlean20", "pret10", "pret20"]:
            t = s[[f, "ex"]].dropna()
            if len(t) < 10: continue
            lr = stats.linregress(t[f], t["ex"])
            res.append({"h": h, "feat": f, "n": len(t), "slope": lr.slope, "t": lr.slope / lr.stderr, "corr": lr.rvalue})
    out["slopes"] = pd.DataFrame(res)
    pr = []
    for h in H:
        for N in (5, 10, 20):
            t = X[X.h == h][[f"lean{N}", f"pret{N}", "ex"]].dropna()
            if len(t) < 20: continue
            A = np.column_stack([np.ones(len(t)), t[f"lean{N}"], t[f"pret{N}"]])
            b, *_ = np.linalg.lstsq(A, t["ex"].values, rcond=None)
            res_ = t["ex"].values - A @ b
            s2 = res_ @ res_ / (len(t) - 3)
            se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
            pr.append({"h": h, "N": N, "b_lean": b[1], "t_lean": b[1] / se[1], "b_pret": b[2], "t_pret": b[2] / se[2], "n": len(t)})
    out["lean given pret"] = pd.DataFrame(pr)

    def grp(df, key):
        g = df.groupby(key)
        return pd.DataFrame({"n": g["ex"].size(), "mean_ex": g["ex"].mean(), "mean_ret": g["ret"].mean(),
                             "up": g["ret"].apply(lambda r: (r > 0).mean()),
                             "t": g["ex"].apply(lambda e: e.mean() / (e.std() / np.sqrt(len(e))) if len(e) > 2 else np.nan)})
    for h in (5, 10, 20):
        s = X[X.h == h].copy()
        s["lean10_q"] = pd.qcut(s["lean10"], 4, labels=False, duplicates="drop")
        out[f"h{h} by lean10 quartile"] = grp(s, "lean10_q")
    for h in (5, 10, 20):
        s = X[X.h == h].copy()
        s["age_b"] = pd.cut(s["age"], [0, 20, 34, 55, 90, 2000]).astype(str)
        out[f"h{h} by age bucket"] = grp(s, "age_b")
    s = X[X.h == 10].copy()
    out["h10 by coin"] = grp(s, "coin")
    out["h10 by year"] = grp(s, "year")
    s["pret20_q"] = pd.qcut(s["pret20"], 4, labels=False, duplicates="drop")
    out["h10 by pret20 quartile"] = grp(s, "pret20_q")
    return out
