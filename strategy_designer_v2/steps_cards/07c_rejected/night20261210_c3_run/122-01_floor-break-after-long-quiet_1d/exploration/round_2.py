def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; lo = b["low"].astype(float).values; hi = b["high"].astype(float).values
            n = len(b)
            minlo = pd.Series(lo).rolling(20).min().shift(1).values
            maxhi = pd.Series(hi).rolling(20).max().shift(1).values
            brk = c < minlo
            nbrk20 = pd.Series(brk.astype(float)).rolling(20, min_periods=1).sum().shift(1).values
            age = np.full(n, np.nan); last = None
            for i in range(n):
                if last is not None: age[i] = i - last
                if brk[i]: last = i
            rc = (b["regime_trend"].values == "rising") & (b["regime_agitation"].values == "calm")
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                d = {"coin": coin, "w": w, "i": i, "rc": rc[i], "brk": bool(brk[i]), "age": age[i],
                     "nprev": nbrk20[i], "depth": (c[i]-minlo[i])/minlo[i] if not np.isnan(minlo[i]) else np.nan,
                     "offhigh": (c[i]-maxhi[i])/maxhi[i] if not np.isnan(maxhi[i]) else np.nan,
                     "day": ts.iloc[i].normalize(), "year": ts.iloc[i].year}
                for h in (1, 2, 5, 10, 15, 20):
                    d[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                # did close come back above the broken floor within 20 days
                if brk[i] and i+1 < n:
                    seg = c[i+1:min(n, i+21)]
                    d["recover20"] = float((seg > minlo[i]).any())
                    d["minret20"] = seg.min()/c[i]-1
                rows.append(d)
    df = pd.DataFrame(rows)
    drift = {h: df[df.i % h == 0][f"f{h}"].dropna().mean() for h in (1, 2, 5, 10, 15, 20)}
    out = {"drift_all": pd.Series(drift)}
    e = df[df.rc & df.brk].copy()
    def cl_t(sub, h):
        x = sub.dropna(subset=[f"f{h}"]).copy()
        x["dev"] = x[f"f{h}"] - drift[h]
        g = x.groupby("day")["dev"].sum()
        if len(g) < 3: return pd.Series({"n": len(x), "days": len(g), "mean": x.dev.mean(), "t": np.nan})
        m = g.sum()/len(x)
        se = g.std(ddof=1)*np.sqrt(len(g))/len(x)
        return pd.Series({"n": len(x), "days": len(g), "mean": x.dev.mean(), "t": m/se, "up_share": (x[f"f{h}"] > 0).mean()})
    # grid cases: first break in each h-grid cell
    res = {}
    for h in (1, 2, 5, 10, 15, 20):
        e2 = e.copy(); e2["cell"] = e2.i // h
        g = e2.sort_values("i").groupby(["coin", "w", "cell"]).head(1)
        res[h] = cl_t(g, h)
    out["rc_breaks_gridcases_vs_drift(long dir)"] = pd.DataFrame(res).T
    out["rc_breaks_recovery"] = pd.Series({"n": e["recover20"].notna().sum(), "share_back_above_floor_20d": e["recover20"].mean(),
                                            "mean_min_ret_20d": e["minret20"].mean()})
    e["repeat"] = np.where(e["nprev"] > 0, "prior_break_in_20d", "first_break")
    out["rc_f10_f20_by_repeat"] = e.groupby("repeat")[["f2", "f5", "f10", "f20"]].agg(["count", "mean"])
    out["corr_spearman_f20"] = pd.Series({k: stats.spearmanr(e[k], e["f20"], nan_policy="omit")[0] for k in ["age", "nprev", "depth", "offhigh"]})
    out["corr_spearman_f10"] = pd.Series({k: stats.spearmanr(e[k], e["f10"], nan_policy="omit")[0] for k in ["age", "nprev", "depth", "offhigh"]})
    out["rc_f20_by_coin"] = e.groupby("coin")["f20"].agg(["count", "mean", lambda s: (s < drift[20]).mean()])
    out["rc_f20_by_window"] = e.groupby("w")["f20"].agg(["count", "mean"])
    out["rc_f20_by_year"] = e.groupby("year")["f20"].agg(["count", "mean"])
    # other rising-calm days: any close below 20d low within last 5 days vs none, f20 grid
    rcg = df[df.rc & (df.i % 20 == 0)]
    out["rc_grid20_f20_mean"] = rcg["f20"].mean()
    out["rc_breaks_count_episodes"] = pd.Series({"break_bars": len(e), "coins": e.coin.nunique(), "windows": e.w.nunique()})
    return out
