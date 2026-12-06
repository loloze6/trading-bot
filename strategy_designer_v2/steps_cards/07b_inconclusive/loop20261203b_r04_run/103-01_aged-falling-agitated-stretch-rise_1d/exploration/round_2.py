def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    hold = {}
    H_list = [1, 3, 5, 10, 20]
    out["coins_windows_present"] = ", ".join(f"{c}:{len(w)}" for c, w in data["bars"].items())
    for coin, wins in data["bars"].items():
        for H in H_list:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            ts = pd.to_datetime(b["timestamp"])
            agec = "debug_info.components.stretch_age.last_history_value"
            ppc = "debug_info.components.stretch_age.post_pipeline_value"
            age = b[agec] if agec in b else pd.Series(np.nan, index=b.index)
            pp = b[ppc] if ppc in b else pd.Series(np.nan, index=b.index)
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            hi60 = b["close"].rolling(60, min_periods=20).max()
            dd = b["close"] / hi60 - 1
            for H in H_list:
                for i in range(0, len(c) - H, H):
                    if not reg.iloc[i]:
                        continue
                    f = pp.iloc[i]
                    if pd.isna(f) or f == 0:
                        continue
                    r = c[i + H] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, H=H, day=ts.iloc[i].normalize(),
                                     year=ts.iloc[i].year, f=float(f),
                                     age=float(age.iloc[i]) if not pd.isna(age.iloc[i]) else np.nan,
                                     dd=dd.iloc[i], r=r, ex=r - hold[(coin, H)]))
    df = pd.DataFrame(rows)
    if df.empty:
        out["empty"] = "no cases"
        return out

    def clt(d, x):
        d = d.dropna(subset=[x, "ex"]).reset_index(drop=True)
        if len(d) < 10 or d[x].std() == 0:
            return (np.nan, np.nan, len(d))
        X = np.column_stack([np.ones(len(d)), d[x].values])
        y = d["ex"].values
        XtX = np.linalg.pinv(X.T @ X)
        beta = XtX @ X.T @ y
        e = y - X @ beta
        S = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        meat = S.T @ S
        G = d["day"].nunique()
        V = XtX @ meat @ XtX * G / max(G - 1, 1)
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        return (beta[1], beta[1] / se, len(d))

    hz = []
    for H in H_list:
        d = df[df.H == H]
        s, t, n = clt(d, "f")
        _, t2, _ = clt(d, "age")
        _, t3, _ = clt(d, "dd")
        hz.append(dict(H=H, n=n, days=d.day.nunique(), slope_f=s, t_f=t, t_age=t2, t_depth=t3,
                       mean_ex=d.ex.mean(), mean_r=d.r.mean()))
    out["by_horizon"] = pd.DataFrame(hz)
    for H, q in [(5, 5), (10, 4), (20, 3)]:
        d = df[df.H == H].copy()
        if len(d) >= q * 3:
            d["ageq"] = pd.qcut(d["age"].rank(method="first"), q, labels=False)
            out[f"h{H}_by_age_q"] = d.groupby("ageq").agg(n=("ex", "size"), age_min=("age", "min"),
                                                         age_max=("age", "max"), ex_mean=("ex", "mean"),
                                                         ex_t=("ex", lambda v: v.mean() / (v.std() / np.sqrt(len(v))) if len(v) > 2 else np.nan))
    d5 = df[df.H == 5]
    def grp(g):
        return pd.Series(dict(n=len(g), corr=g[["age", "ex"]].corr().iloc[0, 1] if len(g) > 3 else np.nan,
                              ex_mean=g.ex.mean(), age_mean=g.age.mean()))
    out["h5_by_coin"] = d5.groupby("coin").apply(grp)
    out["h5_by_window"] = d5.groupby("win").apply(grp)
    out["h5_by_year"] = d5.groupby("year").apply(grp)
    out["corr_age_depth_h5"] = float(d5[["age", "dd"]].corr().iloc[0, 1]) if len(d5) > 3 else np.nan
    # depth quintiles at h5
    if len(d5) >= 15:
        dq = d5.copy()
        dq["ddq"] = pd.qcut(dq["dd"].rank(method="first"), 3, labels=False)
        out["h5_by_depth_tercile"] = dq.groupby("ddq").agg(n=("ex", "size"), dd_mean=("dd", "mean"), ex_mean=("ex", "mean"))
    return out
