def explore(data):
    import numpy as np, pandas as pd, ast, json
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            sd = pd.Series(r1).rolling(30, min_periods=20).std().values
            ppv = np.full(n, np.nan)
            col = "debug_info.components"
            for k in range(n):
                v = df[col].iloc[k] if col in df.columns else None
                try:
                    if isinstance(v, str):
                        try: v = json.loads(v)
                        except Exception: v = ast.literal_eval(v)
                    if isinstance(v, dict) and "scaled_fall" in v:
                        ppv[k] = float(v["scaled_fall"].get("post_pipeline_value", np.nan))
                except Exception:
                    pass
            for k in range(n):
                d = {"coin": coin, "win": w, "pos": k, "day": k,
                     "trend": df["regime_trend"].iloc[k], "agit": df["regime_agitation"].iloc[k],
                     "r1": r1[k], "sd": sd[k], "ppv": ppv[k],
                     "ts": str(df["timestamp"].iloc[k])[:10]}
                for h in (1, 2, 3):
                    d[f"f{h}"] = c[k+h]/c[k]-1 if k+h < n else np.nan
                d["f1b"] = c[k+2]/c[k+1]-1 if k+2 < n else np.nan
                d["f2b"] = c[k+3]/c[k+1]-1 if k+3 < n else np.nan
                rows.append(d)
    A = pd.DataFrame(rows)
    A["fall_sw"] = np.clip(-A["r1"], 0, None)/A["sd"]
    fa = (A["trend"] == "falling") & (A["agit"] == "agitated")
    out = {}
    out["ppv parsed share on FA bars"] = float(A.loc[fa, "ppv"].notna().mean())
    drift = {h: A[A["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (1, 2, 3)}
    d1 = A.groupby("coin")["f1"].mean()
    def clus(g, x, y):
        g = g.dropna(subset=[x, y]).copy()
        X = g[x].values; Y = g[y].values
        Xm = X - X.mean(); b = (Xm*(Y-Y.mean())).sum()/(Xm**2).sum()
        a = Y.mean() - b*X.mean(); e = Y - a - b*X
        s = pd.Series(Xm*e).groupby(g["ts"].values).sum()
        G = len(s); var = (s**2).sum()/((Xm**2).sum()**2)*G/(G-1)
        return b, b/np.sqrt(var), len(g), G
    res = []
    D = A[fa & (A["r1"] < 0)].copy()
    for h in (1, 2, 3):
        for off in range(h):
            g = D[D["pos"] % h == off].copy()
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
            for x in ("fall_sw", "ppv"):
                b, t, n, G = clus(g, x, "ex")
                res.append({"h": h, "grid": off, "x": x, "slope": b, "t_day": t, "n": n, "days": G})
    out["FA down: clustered slope raw vs recorded"] = pd.DataFrame(res)
    # deciles of fall_sw h1, h2, and day-2 alone
    g = D.copy()
    g["ex1"] = g["f1"] - g["coin"].map(d1)
    g["ex_day2"] = g["f1b"] - g["coin"].map(d1)
    g["ex2"] = g["f2"] - 2*g["coin"].map(d1)
    g["ex3"] = g["f3"] - 3*g["coin"].map(d1)
    g["q"] = pd.qcut(g["fall_sw"], 4, labels=False)
    out["FA down quartiles of fall (overlapping, info)"] = g.groupby("q").agg(
        n=("ex1", "size"), fall_sw=("fall_sw", "mean"), ppv=("ppv", "mean"),
        ex1=("ex1", "mean"), ex_day2=("ex_day2", "mean"), ex2=("ex2", "mean"), ex3=("ex3", "mean"))
    # corr raw vs ppv
    gg = D.dropna(subset=["ppv", "fall_sw"])
    out["corr fall_sw vs ppv"] = float(np.corrcoef(gg["fall_sw"], gg["ppv"])[0, 1])
    # day2 alone slope clustered
    b, t, n, G = clus(g, "fall_sw", "ex_day2")
    out["day2 alone slope t"] = pd.Series({"slope": b, "t": t, "n": n, "days": G})
    # FA all days (up days included) slope of f1 on fall_sw
    gA = A[fa].copy(); gA["ex"] = gA["f1"] - gA["coin"].map(d1)
    b, t, n, G = clus(gA, "fall_sw", "ex")
    out["FA all days h1 slope"] = pd.Series({"slope": b, "t": t, "n": n, "days": G})
    # by coin, h1 clustered
    rc = []
    for coin, gc in g.groupby("coin"):
        if len(gc) < 15: continue
        b, t, n, G = clus(gc, "fall_sw", "ex1")
        rc.append({"coin": coin, "slope": b, "t": t, "n": n})
    out["FA down h1 by coin"] = pd.DataFrame(rc)
    return out
