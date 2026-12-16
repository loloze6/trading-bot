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
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not rc[i]:
                        continue
                    r = c[i + h] / c[i] - 1
                    d = {"coin": coin, "w": w, "h": h, "ret": r, "ex": r - drift[(coin, h)],
                         "age": age[i], "year": pd.Timestamp(df["timestamp"].iloc[i]).year, "day": i}
                    for k, val in feats.items():
                        d[k] = val[i]
                    rows.append(d)
    X = pd.DataFrame(rows)
    out = {}
    out["cells by h"] = X.groupby("h").agg(n=("ex", "size"), mean_ret=("ret", "mean"), mean_ex=("ex", "mean"))
    res = []
    for h in H:
        s = X[X.h == h]
        for f in ["age", "lean5", "lean10", "lean20", "cntlean10", "pret10", "pret20"]:
            t = s[[f, "ex"]].dropna()
            if len(t) < 10: continue
            lr = stats.linregress(t[f], t["ex"])
            res.append({"h": h, "feat": f, "n": len(t), "slope": lr.slope, "t": lr.slope / lr.stderr, "corr": lr.rvalue})
    out["slopes"] = pd.DataFrame(res)
    # partial: lean10 controlling pret10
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
    s = X[X.h == 10].copy()
    s["lean10_q"] = pd.qcut(s["lean10"], 4, labels=False, duplicates="drop")
    out["h10 by lean10 quartile"] = s.groupby("lean10_q").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_ret=("ret", "mean"), up=("ret", lambda r: (r > 0).mean()))
    s["age_b"] = pd.cut(s["age"], [0, 20, 34, 55, 90, 2000])
    out["h10 by age bucket"] = s.groupby("age_b").agg(n=("ex", "size"), mean_ex=("ex", "mean"), up=("ret", lambda r: (r > 0).mean()))
    s5 = X[X.h == 5].copy()
    s5["lean10_q"] = pd.qcut(s5["lean10"], 4, labels=False, duplicates="drop")
    out["h5 by lean10 quartile"] = s5.groupby("lean10_q").agg(n=("ex", "size"), mean_ex=("ex", "mean"), up=("ret", lambda r: (r > 0).mean()))
    out["h10 by coin"] = s.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"), corr_lean=("ex", lambda e: np.corrcoef(e, s.loc[e.index, "lean10"].fillna(0))[0, 1]))
    out["h10 by year"] = s.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"), corr_lean=("ex", lambda e: np.corrcoef(e, s.loc[e.index, "lean10"].fillna(0))[0, 1]) if len(e) > 2 else np.nan)
    return out
