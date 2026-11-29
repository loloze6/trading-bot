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
            g = fwd[pos % H == 0].dropna()
            allg.append(g)
            r = c.pct_change()
            up = (r > 0).astype(int)
            # run of up closes ending at bar t (inclusive)
            run = up.groupby((up == 0).cumsum()).cumsum()
            prevrun = run.shift(1)
            # gain of the run that ended at t-1
            lc = np.log(c)
            runstart_close = []
            gain = np.full(len(df), np.nan)
            pr = prevrun.values
            for i in range(1, len(df)):
                k = pr[i]
                if k is not None and not np.isnan(k) and k >= 1 and i - 1 - int(k) >= 0:
                    gain[i] = c.iloc[i-1] / c.iloc[i-1-int(k)] - 1
            ret6 = c / c.shift(6) - 1
            ret36 = c / c.shift(36) - 1
            ret180 = c / c.shift(180) - 1
            vol30 = r.rolling(36).std()
            volrel = vol30 / r.rolling(180).std()
            ts = pd.to_datetime(df["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": pos, "cell": pos // H,
                "fwd": fwd.values, "r": r.values, "run": run.values,
                "prevrun": prevrun.values, "gain": gain,
                "brk": ((r < 0) & (prevrun >= 1)).values,
                "fc": ((df["regime"] != "chop")).values,
                "ret6": ret6.values, "ret36": ret36.values, "ret180": ret180.values,
                "volrel": volrel.values,
                "hour": ts.dt.hour.values, "wd": ts.dt.weekday.values,
                "day": ts.dt.floor("D").values,
                "alloc": df["postRebalance_current_allocation"].values,
            })
            rows.append(d)
        drift[coin] = pd.concat(allg).mean()
    A = pd.concat(rows, ignore_index=True)
    A["drift"] = A["coin"].map(drift)
    A["shortu"] = -(A["fwd"] - A["drift"])
    A = A.dropna(subset=["fwd"])

    def dct(sub, col="shortu"):
        s = sub.dropna(subset=[col])
        if len(s) < 5:
            return pd.Series({"n": len(s), "mean": np.nan, "t": np.nan, "days": 0})
        dev = s[col] - s[col].mean()
        g = dev.groupby(s["day"]).sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "mean": s[col].mean(), "t": s[col].mean() / se if se > 0 else np.nan, "days": D})

    def firstcell(sub):
        return sub.groupby(["coin", "w", "cell"]).head(1)

    out = {}
    out["drift18"] = pd.Series(drift)
    out["share_fc"] = A["fc"].mean()
    ev = A[A["brk"]]
    for lab, sub in [("fc", ev[ev.fc]), ("out", ev[~ev.fc])]:
        s = firstcell(sub)
        s = s.assign(rb=pd.cut(s.prevrun, [0, 1, 2, 3, 4, 6, 30]))
        out[f"brk_by_run_{lab}"] = s.groupby("rb").apply(dct)
        s = s.assign(gq=pd.qcut(s.gain, 5, duplicates="drop"))
        out[f"brk_by_gain_{lab}"] = s.groupby("gq").apply(dct)
    # all bars, grid, by 6-bar and 36-bar return quintiles, in fc vs out
    G = A[A.pos % H == 0]
    for lab, sub in [("fc", G[G.fc]), ("out", G[~G.fc])]:
        s = sub.dropna(subset=["ret6"]).assign(q=lambda x: pd.qcut(x.ret6, 5))
        out[f"grid_ret6_{lab}"] = s.groupby("q").apply(dct)
        s = sub.dropna(subset=["ret36"]).assign(q=lambda x: pd.qcut(x.ret36, 5))
        out[f"grid_ret36_{lab}"] = s.groupby("q").apply(dct)
        s = sub.dropna(subset=["volrel"]).assign(q=lambda x: pd.qcut(x.volrel, 5))
        out[f"grid_volrel_{lab}"] = s.groupby("q").apply(dct)
    out["grid_hour_all"] = G.groupby("hour").apply(dct)
    out["grid_wd_all"] = G.groupby("wd").apply(dct)
    return out
