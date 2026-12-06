def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    hold = {}
    H_list = [1, 3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        # coin mean returns per horizon on all grid bars of all windows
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
            age = b.get("debug_info.components.stretch_age.last_history_value")
            pp = b.get("debug_info.components.stretch_age.post_pipeline_value")
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            # depth: drawdown from 60-day high within window
            hi60 = b["close"].rolling(60, min_periods=20).max()
            dd = b["close"] / hi60 - 1
            for H in H_list:
                for i in range(0, len(c) - H, H):
                    if not reg.iloc[i]:
                        continue
                    f = pp.iloc[i] if pp is not None else np.nan
                    if pd.isna(f) or f == 0:
                        continue
                    r = c[i + H] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, H=H, day=ts.iloc[i].normalize(),
                                     year=ts.iloc[i].year, f=f,
                                     age=age.iloc[i] if age is not None else np.nan,
                                     dd=dd.iloc[i], r=r, ex=r - hold[(coin, H)]))
    df = pd.DataFrame(rows)
    if df.empty:
        return {"empty": "no cases"}

    def clt(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10:
            return (np.nan, np.nan, len(d))
        X = np.column_stack([np.ones(len(d)), d[x].values])
        y = d["ex"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, g in d.assign(e=e).groupby("day"):
            idx = d.index.get_indexer(g.index)
            s = (X[idx] * e[idx, None]).sum(0)
            meat += np.outer(s, s)
        G = d["day"].nunique()
        V = XtX @ meat @ XtX * G / max(G - 1, 1)
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(d))

    hz = []
    for H in H_list:
        d = df[df.H == H].reset_index(drop=True)
        s, t, n = clt(d, "f")
        s2, t2, _ = clt(d, "age")
        s3, t3, _ = clt(d, "dd")
        hz.append(dict(H=H, n=n, days=d.day.nunique(), slope_f=s, t_f=t, t_age=t2, t_depth=t3,
                       mean_ex=d.ex.mean(), mean_r=d.r.mean()))
    out["by_horizon"] = pd.DataFrame(hz)
    d5 = df[df.H == 5].reset_index(drop=True)
    d5["ageq"] = pd.qcut(d5["age"].rank(method="first"), 5, labels=False)
    out["h5_by_age_quintile"] = d5.groupby("ageq").agg(n=("ex", "size"), age_mean=("age", "mean"),
                                                       ex_mean=("ex", "mean"), r_mean=("r", "mean"))
    out["h5_by_coin"] = d5.groupby("coin").apply(lambda g: pd.Series(dict(
        n=len(g), corr=g[["age", "ex"]].corr().iloc[0, 1] if len(g) > 3 else np.nan, ex_mean=g.ex.mean())))
    out["h5_by_window"] = d5.groupby("win").apply(lambda g: pd.Series(dict(
        n=len(g), corr=g[["age", "ex"]].corr().iloc[0, 1] if len(g) > 3 else np.nan, ex_mean=g.ex.mean())))
    out["h5_by_year"] = d5.groupby("year").apply(lambda g: pd.Series(dict(
        n=len(g), corr=g[["age", "ex"]].corr().iloc[0, 1] if len(g) > 3 else np.nan, ex_mean=g.ex.mean())))
    d10 = df[df.H == 10].reset_index(drop=True)
    d10["ageq"] = pd.qcut(d10["age"].rank(method="first"), 5, labels=False)
    out["h10_by_age_quintile"] = d10.groupby("ageq").agg(n=("ex", "size"), age_mean=("age", "mean"),
                                                         ex_mean=("ex", "mean"))
    d20 = df[df.H == 20].reset_index(drop=True)
    d20["ageq"] = pd.qcut(d20["age"].rank(method="first"), 4, labels=False)
    out["h20_by_age_quartile"] = d20.groupby("ageq").agg(n=("ex", "size"), age_mean=("age", "mean"),
                                                         ex_mean=("ex", "mean"))
    out["corr_age_depth_h5"] = float(d5[["age", "dd"]].corr().iloc[0, 1])
    out["coins_windows"] = f"{df.coin.nunique()} coins, {df.win.nunique()} windows"
    return out
