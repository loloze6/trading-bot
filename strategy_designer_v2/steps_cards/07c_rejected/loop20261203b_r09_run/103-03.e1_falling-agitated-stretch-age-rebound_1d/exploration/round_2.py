def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(n); run = 0
            for i in range(n):
                run = run + 1 if fa[i] else 0
                age[i] = run
            raw = b.get("debug_info.components.stretch_age.last_history_value")
            alloc = b["postRebalance_current_allocation"].values
            mx = pd.Series(c).rolling(60, min_periods=20).max().values
            depth = c / mx - 1
            r20 = pd.Series(c).pct_change(20).values
            for i in range(n):
                if not fa[i]:
                    continue
                r = {"coin": coin, "w": w, "i": i, "age": age[i],
                     "raw": raw.iloc[i] if raw is not None else np.nan,
                     "fc": b["forecast"].iloc[i], "alloc": alloc[i], "depth": depth[i], "r20": r20[i],
                     "f1": c[i+1]/c[i]-1 if i+1 < n else np.nan}
                for h in (3, 5, 10):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                    r[f"g{h}"] = (i % h == 0)
                rows.append(r)
    d = pd.DataFrame(rows)
    # daily next-day return by raw age quintile (all regime days)
    dd = d.dropna(subset=["f1", "raw"]).copy()
    dd["aq"] = pd.qcut(dd["raw"], 5, duplicates="drop")
    out["nextday_by_rawage_q"] = dd.groupby("aq")["f1"].agg(["count", "mean", "std"])
    out["nextday_by_rawage_q_coin"] = dd.groupby(["coin", "aq"])["f1"].mean().unstack()
    out["fc_vs_raw_corr"] = float(dd[["fc", "raw"]].corr().iloc[0, 1])
    out["share_fc_pos"] = float((dd["fc"] > 0).mean())
    out["fc_pos_by_rawage_q"] = dd.groupby("aq")["fc"].apply(lambda s: (s > 0).mean())
    # 5d grid, raw age halves, by coin
    g = d[d["g5"] & d["f5"].notna()].copy()
    g["old"] = g["raw"] > g["raw"].median()
    out["5d_by_coin_oldhalf"] = g.groupby(["coin", "old"])["f5"].agg(["count", "mean"])
    # partial: age and depth together on 5d grid
    gg = g[["raw", "depth", "r20", "f5"]].dropna()
    X = np.column_stack([np.ones(len(gg)), gg["raw"], gg["depth"]])
    beta, res, *_ = np.linalg.lstsq(X, gg["f5"].values, rcond=None)
    resid = gg["f5"].values - X @ beta
    s2 = resid @ resid / (len(gg) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["5d_multi_age_depth"] = pd.DataFrame({"coef": beta, "t": beta / se}, index=["const", "raw", "depth"])
    out["5d_n"] = len(gg)
    # book next-day by allocation>0 vs not
    dd["inpos"] = dd["alloc"] > 0
    out["nextday_by_inpos"] = dd.groupby("inpos")["f1"].agg(["count", "mean"])
    # stretch-level: per stretch, return over its first 10 days vs after day 30
    d["sid"] = (d["age"] == 1).cumsum()
    st = []
    for sid, s in d.groupby("sid"):
        s = s.sort_values("i")
        st.append({"len": len(s), "ret_all": (1 + s["f1"].fillna(0)).prod() - 1,
                   "ret_first10": (1 + s["f1"].fillna(0).iloc[:10]).prod() - 1,
                   "ret_after20": (1 + s["f1"].fillna(0).iloc[20:]).prod() - 1 if len(s) > 20 else np.nan})
    out["stretches"] = pd.DataFrame(st).describe()
    return out
