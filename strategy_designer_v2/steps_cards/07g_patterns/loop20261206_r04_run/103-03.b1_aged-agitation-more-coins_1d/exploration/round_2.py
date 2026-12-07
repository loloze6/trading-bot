def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        v = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            idx = np.arange(0, len(c) - 5, 5)
            v += list(c.values[idx + 5] / c.values[idx] - 1)
        drift[coin] = np.mean(v)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            fwd5 = c.shift(-5) / c - 1
            r1 = c / c.shift(1) - 1
            vol20 = r1.rolling(20).std()
            vol60 = r1.rolling(60, min_periods=40).std()
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            fall = (b["regime_trend"] == "falling").values
            agi = (b["regime_agitation"] == "agitated").values
            def runlen(m):
                out = np.zeros(n); k = 0
                for i in range(n):
                    k = k + 1 if m[i] else 0
                    out[i] = k
                return out
            run = runlen(fa); runf = runlen(fall); runa = runlen(agi)
            col = "debug_info.components.agitation_age.last_history_value"
            if col in b.columns:
                aage = pd.to_numeric(b[col], errors="coerce").values
            else:
                aage = np.full(n, np.nan)
            hi_all = c.cummax()
            dd = c / hi_all - 1
            ts = pd.to_datetime(b["timestamp"])
            alloc = b["postRebalance_current_allocation"].astype(float).values
            for i in range(0, n, 5):
                if not fa[i] or np.isnan(fwd5.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), ex=fwd5.iloc[i] - drift[coin],
                                 run=run[i], trunc=int(run[i] == i + 1), runf=runf[i], runa=runa[i],
                                 aage=aage[i], vol20=vol20.iloc[i], vratio=vol20.iloc[i] / vol60.iloc[i],
                                 dd=dd.iloc[i], alloc=alloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    out["truncated share"] = f"{df['trunc'].mean():.3f} of {len(df)}"
    def cl_t(d, xcols):
        d = d.dropna(subset=xcols + ["ex"])
        X = np.column_stack([np.ones(len(d))] + [d[x].values for x in xcols])
        y = d["ex"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((X.shape[1], X.shape[1]))
        for _, g in d.reset_index(drop=True).groupby("day").groups.items():
            s = (X[g] * e[g][:, None]).sum(0)
            meat += np.outer(s, s)
        G = d["day"].nunique(); N = len(d); k = X.shape[1]
        V = XtXi @ meat @ XtXi * G / (G - 1) * (N - 1) / (N - k)
        return {x: (beta[j + 1], beta[j + 1] / np.sqrt(V[j + 1, j + 1])) for j, x in enumerate(xcols)}, N, G
    res = []
    for spec in [["run"], ["runf"], ["runa"], ["aage"], ["vol20"], ["vratio"], ["dd"],
                 ["run", "vol20"], ["run", "dd"], ["aage", "run"], ["run", "vratio"]]:
        r, N, G = cl_t(df, spec)
        res.append(dict(spec="+".join(spec), N=N, days=G,
                        **{f"b_{k}": v[0] for k, v in r.items()}, **{f"t_{k}": v[1] for k, v in r.items()}))
    out["clustered OLS"] = pd.DataFrame(res).round(5)
    ntr = df[df["trunc"] == 0]
    r, N, G = cl_t(ntr, ["run"])
    out["run, untruncated only"] = f"b {r['run'][0]:.5f} t {r['run'][1]:.2f} N {N} days {G}"
    q = pd.qcut(df["run"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["run quartiles"] = df.groupby(q).agg(n=("ex", "size"), run_mean=("run", "mean"), ex=("ex", "mean"),
                                             share_pos=("ex", lambda s: (s > 0).mean())).round(4)
    out["run quartiles by coin"] = df.groupby(["coin", q])["ex"].mean().unstack().round(4)
    d2 = df.dropna(subset=["vol20"])
    q2 = pd.qcut(d2["vol20"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["vol20 terciles by coin"] = d2.groupby(["coin", q2])["ex"].mean().unstack().round(4)
    out["corr run-vol20-dd-aage"] = df[["run", "runf", "runa", "aage", "vol20", "vratio", "dd"]].corr(method="spearman").round(2)
    return out
