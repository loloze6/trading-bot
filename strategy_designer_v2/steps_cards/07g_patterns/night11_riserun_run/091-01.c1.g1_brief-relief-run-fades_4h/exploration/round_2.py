def explore(data):
    import numpy as np, pandas as pd
    H = 18
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allg = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            pos = np.arange(len(df))
            allg.append(fwd[pos % H == 0].dropna())
            r = c.pct_change()
            up = (r > 0).astype(int)
            run = up.groupby((up == 0).cumsum()).cumsum()
            prevrun = run.shift(1)
            ret60d = c / c.shift(360) - 1
            v = r.rolling(180).std()
            vpct = v.rolling(1000, min_periods=300).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            trend = np.where(ret60d > 0.10, "rising", np.where(ret60d < -0.10, "falling", "choppy"))
            trend = np.where(ret60d.isna(), "na", trend)
            agit = np.where(vpct.isna(), "na", np.where(vpct > 0.5, "agitated", "calm"))
            ts = pd.to_datetime(df["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": pos, "cell": pos // H,
                "fwd": fwd.values, "prevrun": prevrun.values,
                "brk": ((r < 0) & (prevrun >= 1)).values,
                "fc": (df["regime"] != "chop").values,
                "ret36": (c / c.shift(36) - 1).values,
                "ret18": (c / c.shift(18) - 1).values,
                "trend": trend, "agit": agit,
                "day": ts.dt.floor("D").values,
                "year": ts.dt.year.values,
            })
            rows.append(d)
        drift[coin] = pd.concat(allg).mean()
    A = pd.concat(rows, ignore_index=True)
    A["drift"] = A["coin"].map(drift)
    A["shortu"] = -(A["fwd"] - A["drift"])
    A["longu"] = -A["shortu"]
    A = A.dropna(subset=["fwd"])
    A["prof"] = A["trend"] + " " + A["agit"]

    def dct(sub, col="shortu"):
        s = sub.dropna(subset=[col])
        if len(s) < 5:
            return pd.Series({"n": len(s), "mean": np.nan, "t": np.nan, "days": 0})
        dev = s[col] - s[col].mean()
        g = dev.groupby(s["day"]).sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "mean": s[col].mean(), "t": s[col].mean() / se if se > 0 else np.nan, "days": D})

    out = {}
    out["prof_share"] = A["prof"].value_counts(normalize=True)
    out["prof_vs_fc"] = pd.crosstab(A["prof"], A["fc"])
    # long runs (>=4) continuation, by profile, long direction
    ev = A[A.brk].groupby(["coin", "w", "cell"]).head(1)
    lr = ev[ev.prevrun >= 4]
    out["longrun_long_by_prof"] = lr.groupby("prof").apply(lambda s: dct(s, "longu"))
    out["longrun_long_by_coin"] = lr.groupby("coin").apply(lambda s: dct(s, "longu"))
    out["longrun_long_by_year"] = lr.groupby("year").apply(lambda s: dct(s, "longu"))
    # run length graded in long direction, all profiles
    ev2 = ev.assign(rb=pd.cut(ev.prevrun, [0, 2, 3, 4, 5, 7, 30]))
    out["brk_run_long_all"] = ev2.groupby("rb").apply(lambda s: dct(s, "longu"))
    # 6-day fall continuation in falling calm (own profile), graded
    G = A[A.pos % H == 0]
    fcg = G[G.prof == "falling calm"].dropna(subset=["ret36"])
    fcg = fcg.assign(q=pd.qcut(fcg.ret36, 5))
    out["fallcalm_ret36"] = fcg.groupby("q").apply(dct)
    out["fallcalm_ret36_corr"] = pd.Series({"spearman": fcg[["ret36", "shortu"]].corr("spearman").iloc[0, 1], "n": len(fcg)})
    # all grid by profile, short dir
    out["grid_by_prof_short"] = G.groupby("prof").apply(dct)
    # ret36 quintiles by profile, short dir, bottom quintile only
    res = {}
    for p, s in G.dropna(subset=["ret36"]).groupby("prof"):
        if len(s) < 100: continue
        s = s.assign(q=pd.qcut(s.ret36, 5, labels=False))
        b = dct(s[s.q == 0]); tp = dct(s[s.q == 4])
        res[p] = pd.Series({"bot_mean": b["mean"], "bot_t": b["t"], "bot_n": b["n"], "top_mean": tp["mean"], "top_t": tp["t"], "top_n": tp["n"]})
    out["ret36_extremes_by_prof"] = pd.DataFrame(res).T
    return out
