def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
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
            gain = np.full(len(df), np.nan)
            pr = prevrun.values
            for i in range(1, len(df)):
                k = pr[i]
                if not np.isnan(k) and k >= 1 and i - 1 - int(k) >= 0:
                    gain[i] = c.iloc[i-1] / c.iloc[i-1-int(k)] - 1
            ret60d = c / c.shift(360) - 1
            vol30 = r.rolling(180).std()
            ts = pd.to_datetime(df["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w, "wn": int(w[1:]), "pos": pos, "cell": pos // H,
                "fwd": fwd.values, "prevrun": prevrun.values, "gain": gain,
                "brk": ((r < 0) & (prevrun >= 1)).values,
                "ret60d": ret60d.values,
                "gainz": (gain / (vol30 * np.sqrt(np.maximum(prevrun, 1)))).values,
                "day": ts.dt.floor("D").values,
            })
            rows.append(d)
        drift[coin] = pd.concat(allg).mean()
    A = pd.concat(rows, ignore_index=True)
    A["drift"] = A["coin"].map(drift)
    A["longu"] = A["fwd"] - A["drift"]
    A = A.dropna(subset=["fwd"])

    def dct(sub, col="longu"):
        s = sub.dropna(subset=[col])
        if len(s) < 5:
            return pd.Series({"n": len(s), "mean": np.nan, "t": np.nan, "days": 0})
        dev = s[col] - s[col].mean()
        g = dev.groupby(s["day"]).sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "mean": s[col].mean(), "t": s[col].mean() / se if se > 0 else np.nan, "days": D})

    ev = A[A.brk].groupby(["coin", "w", "cell"]).head(1).copy()
    out = {}
    out["run_ge4_all"] = dct(ev[ev.prevrun >= 4])
    out["run_ge5_all"] = dct(ev[ev.prevrun >= 5])
    out["run_le2_all"] = dct(ev[ev.prevrun <= 2])
    out["spearman_run_longu"] = pd.Series(stats.spearmanr(ev.prevrun, ev.longu, nan_policy="omit")[:2], index=["rho", "p"])
    lr = ev[ev.prevrun >= 4]
    out["run_ge4_by_windowhalf"] = lr.groupby(pd.cut(lr.wn, [0, 6, 12, 18])).apply(dct)
    out["run_ge4_by_trend"] = lr.groupby(pd.cut(lr.ret60d, [-5, -0.1, 0.1, 50])).apply(dct)
    out["run_ge4_by_gainz_tercile"] = lr.dropna(subset=["gainz"]).pipe(lambda s: s.groupby(pd.qcut(s.gainz, 3)).apply(dct))
    out["spearman_gainz_longu_ge3"] = pd.Series(stats.spearmanr(ev[ev.prevrun >= 3].gainz, ev[ev.prevrun >= 3].longu, nan_policy="omit")[:2], index=["rho", "p"])
    return out
