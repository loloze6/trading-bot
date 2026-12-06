def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        allr = {h: [] for h in (3,5,10)}
        for w, b in wins.items():
            c = b["close"].values; n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i+h]/c[i]-1)
        cm = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            ts = pd.to_datetime(b["timestamp"])
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            fall = (b["regime_trend"] == "falling").values
            ag = (b["regime_agitation"] == "agitated").values
            def runlen(m):
                r = np.zeros(n); k = 0
                for i in range(n):
                    k = k + 1 if m[i] else 0; r[i] = k
                return r
            rage = runlen(reg); fage = runlen(fall); aage = runlen(ag)
            agecol = b.get("debug_info.components.agit_age.last_history_value")
            hi = pd.Series(c).rolling(90, min_periods=20).max().values
            for i in range(0, n - 5, 5):
                if not reg[i]:
                    continue
                r = {"win": w, "year": ts.iloc[i].year, "regage": rage[i], "fallage": fage[i], "agage_inwin": aage[i],
                     "agit_age": agecol.iloc[i] if agecol is not None else np.nan,
                     "first_in_win": rage[i] == i + 1, "depth": c[i]/hi[i]-1,
                     "fc": b["forecast"].iloc[i], "pos": b["postRebalance_current_allocation"].iloc[i]}
                for h in (3,5,10):
                    if i + h < n:
                        r[f"x{h}"] = c[i+h]/c[i]-1 - cm[h]
                rows.append(r)
    d = pd.DataFrame(rows)
    out["n_regime_grid_cases"] = len(d)
    out["share_regage_starts_at_window_start"] = d["first_in_win"].mean()
    out["corr_ages"] = d[["regage","fallage","agit_age","depth","x5"]].corr()
    hz = {}
    for var in ("regage","fallage","agit_age"):
        for h in (3,5,10):
            s = d[[var, f"x{h}"]].dropna()
            sl = stats.linregress(s[var], s[f"x{h}"])
            hz[f"{var}_h{h}"] = {"n": len(s), "slope_per100d": sl.slope*100, "t": sl.slope/sl.stderr,
                                "spearman": stats.spearmanr(s[var], s[f"x{h}"]).correlation}
    out["slopes"] = pd.DataFrame(hz).T
    d["rq"] = pd.qcut(d["regage"].rank(method="first"), 3, labels=False)
    out["by_regage_tercile"] = d.groupby("rq").agg(n=("x5","count"), rmin=("regage","min"), rmax=("regage","max"),
                                                   agit_mean=("agit_age","mean"), x3=("x3","mean"), x5=("x5","mean"), x10=("x10","mean"))
    d["aq"] = pd.qcut(d["agit_age"].rank(method="first"), 3, labels=False)
    out["by_agitage_tercile"] = d.groupby("aq").agg(n=("x5","count"), amin=("agit_age","min"), amax=("agit_age","max"),
                                                    regage_mean=("regage","mean"), x5=("x5","mean"), x10=("x10","mean"))
    out["by_window"] = d.groupby("win").agg(n=("x5","count"), agit=("agit_age","mean"), regage=("regage","mean"), x5=("x5","mean"))
    # book daily returns on regime days, by agitation age tercile
    dd = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            age = b.get("debug_info.components.agit_age.last_history_value")
            nxt = b["close"].shift(-1)/b["close"] - 1
            g = b["postRebalance_current_allocation"] * nxt
            dd.append(pd.DataFrame({"reg": reg, "age": age, "g": g, "nxt": nxt, "pos": b["postRebalance_current_allocation"]}))
    dd = pd.concat(dd).dropna(subset=["g"])
    dd = dd[dd["reg"]]
    dd["aq"] = pd.qcut(dd["age"].rank(method="first"), 3, labels=False)
    out["book_bar_gain_by_age_tercile"] = dd.groupby("aq").agg(n=("g","count"), age_min=("age","min"), age_max=("age","max"),
                                                              gain_bps=("g", lambda s: s.mean()*1e4), coin_bps=("nxt", lambda s: s.mean()*1e4), pos=("pos","mean"))
    return out
