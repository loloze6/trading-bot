def explore(data):
    import pandas as pd, numpy as np, json, ast

    def get_age(v):
        if isinstance(v, str):
            try: v = json.loads(v)
            except Exception:
                try: v = ast.literal_eval(v)
                except Exception: return np.nan
        if isinstance(v, dict):
            a = v.get("agitation_age")
            if isinstance(a, dict):
                try: return float(a.get("last_history_value"))
                except Exception: return np.nan
        return np.nan

    H = [5, 10, 20]
    rows = []; drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(b)
            col = "debug_info.components.agitation_age.last_history_value"
            age = pd.to_numeric(b[col], errors="coerce").values if col in b.columns else b["debug_info.components"].map(get_age).values
            fa = (b["regime_trend"] == "falling").values
            fg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            trun = np.zeros(n); frun = np.zeros(n); censored = np.zeros(n, bool)
            for i in range(n):
                trun[i] = (trun[i-1] + 1 if i > 0 else 1) if fa[i] else 0
                frun[i] = (frun[i-1] + 1 if i > 0 else 1) if fg[i] else 0
                censored[i] = fa[i] and trun[i] == i + 1
            for h in H:
                for i in range(0, n - h, h):
                    allr[h].append(c[i+h]/c[i]-1)
            roll_min = pd.Series(c).rolling(30, min_periods=5).min().values
            for i in range(0, n, 5):
                if fg[i]:
                    # days since last 30-day low
                    j = i; 
                    while j > 0 and c[j] > roll_min[i] * 1.0000001: j -= 1
                    r = {"coin": coin, "win": w, "age": age[i], "trend_run": trun[i], "fg_run": frun[i],
                         "cens": censored[i], "since_low": i - j,
                         "year": pd.Timestamp(b.loc[i, "timestamp"]).year,
                         "day": str(pd.Timestamp(b.loc[i, "timestamp"]).date())}
                    for h in H:
                        r[f"r{h}"] = c[i+h]/c[i]-1 if i + h < n else np.nan
                    rows.append(r)
        for h in H:
            drift[(coin, h)] = np.mean(allr[h])
    d = pd.DataFrame(rows)
    for h in H:
        d[f"x{h}"] = d[f"r{h}"] - d["coin"].map(lambda k: drift[(k, h)])

    def ols(df, xcols, ycol):
        df = df[xcols + [ycol, "day"]].dropna().reset_index(drop=True)
        if len(df) < 15: return {}
        X = np.column_stack([np.ones(len(df))] + [df[x].values for x in xcols]); y = df[ycol].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X); k = X.shape[1]; meat = np.zeros((k, k))
        for _, g in df.groupby("day"):
            s = X[g.index].T @ e[g.index]; meat += np.outer(s, s)
        G = df["day"].nunique()
        V = XtXi @ meat @ XtXi * G/(G-1) * (len(df)-1)/(len(df)-k)
        res = {"n": len(df), "days": G}
        for m, x in enumerate(xcols): res[f"t_{x}"] = beta[m+1]/np.sqrt(V[m+1, m+1])
        return res

    out = {}
    tab = {}
    for h in H:
        for xs in [["trend_run"], ["fg_run"], ["since_low"], ["age"], ["trend_run", "age"], ["trend_run", "since_low"]]:
            tab[f"{h}d " + "+".join(xs)] = ols(d, xs, f"x{h}")
    out["regressions"] = pd.DataFrame(tab).T
    out["trend_run censored share"] = float(d["cens"].mean())
    tab2 = {}
    for h in H:
        tab2[f"{h}d trend_run uncensored"] = ols(d[~d["cens"]], ["trend_run"], f"x{h}")
    out["uncensored"] = pd.DataFrame(tab2).T
    d["tq"] = pd.qcut(d["trend_run"].rank(method="first"), 4, labels=False)
    out["by trend_run quartile"] = d.groupby("tq").agg(n=("x5", "size"), tmin=("trend_run", "min"), tmax=("trend_run", "max"),
        x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), r10=("r10", "mean"))
    bc = {}
    for k, g in d.groupby("coin"):
        bc[k] = {**{f"5d_{a}": b for a, b in ols(g, ["trend_run"], "x5").items()}, **{f"10d_{a}": b for a, b in ols(g, ["trend_run"], "x10").items()}}
    out["trend_run by coin"] = pd.DataFrame(bc).T
    by = {}
    for k, g in d.groupby("year"):
        by[k] = {**ols(g, ["trend_run"], "x10"), "mean_run": g["trend_run"].mean()}
    out["trend_run by year (10d)"] = pd.DataFrame(by).T
    return out
