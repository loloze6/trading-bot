def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = np.column_stack([b[f"other_close_{k}"].astype(float).values for k in range(1, 12)])
            n = len(c)
            for t in range(0, n, 3):
                if t < 3 or t + 3 >= n:
                    continue
                r_own = c[t] / c[t-3] - 1
                fwd = c[t+3] / c[t] - 1
                fwd1 = c[t+1] / c[t] - 1
                ro = oc[t] / oc[t-3] - 1
                ro = ro[np.isfinite(ro)]
                if len(ro) < 3 or not np.isfinite(r_own) or not np.isfinite(fwd):
                    continue
                share_down = np.mean(ro < 0)
                mkt = np.median(ro)
                ts = pd.Timestamp(b["timestamp"].iloc[t])
                rows.append(dict(coin=coin, w=w, day=ts.normalize(), year=ts.year, wd=ts.weekday(),
                                 r_own=r_own, fwd=fwd, fwd1=fwd1, share_down=share_down, mkt=mkt,
                                 nothers=len(ro), trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)
    drift = df.groupby("coin")["fwd"].mean()
    df["fwd_x"] = df["fwd"] - df["coin"].map(drift)
    df["sgn"] = np.sign(df["r_own"])
    df = df[df["sgn"] != 0]
    df["cont"] = df["fwd_x"] * df["sgn"]          # continuation of own move
    df["share_with"] = np.where(df["sgn"] < 0, df["share_down"], 1 - df["share_down"])
    df["broad"] = np.where(df["share_with"] > 0.5, "broad", "lone")
    df["dir"] = np.where(df["sgn"] < 0, "fall", "rise")
    df["idio"] = df["r_own"] - df["mkt"]

    def summ(g):
        x = g["cont"]
        return pd.Series({"n": len(x), "mean_cont": x.mean(),
                          "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    out["by_dir_breadth"] = df.groupby(["dir", "broad"]).apply(summ)
    out["by_trend_dir_breadth"] = df.groupby(["trend", "dir", "broad"]).apply(summ)
    out["by_agit_dir_breadth"] = df.groupby(["agit", "dir", "broad"]).apply(summ)
    # regressions: forward excess on idio and market parts
    res = {}
    for name, g in [("all", df)] + [(f"trend_{k}", v) for k, v in df.groupby("trend")]:
        X = np.column_stack([np.ones(len(g)), g["idio"], g["mkt"]])
        y = g["fwd_x"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        s2 = resid @ resid / (len(y) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        res[name] = dict(n=len(g), b_idio=beta[1], t_idio=beta[1]/se[1], b_mkt=beta[2], t_mkt=beta[2]/se[2])
    out["reg_fwd_on_idio_mkt"] = pd.DataFrame(res).T
    # quintiles of idio move -> forward excess (raw signed fwd_x)
    df["q_idio"] = pd.qcut(df["idio"], 5, labels=False)
    out["idio_quintile"] = df.groupby("q_idio").agg(n=("fwd_x", "size"), idio=("idio", "mean"),
                                                     fwd_x=("fwd_x", "mean"), fwd_sd=("fwd_x", "std"))
    df["q_mkt"] = pd.qcut(df["mkt"], 5, labels=False)
    out["mkt_quintile"] = df.groupby("q_mkt").agg(n=("fwd_x", "size"), mkt=("mkt", "mean"),
                                                   fwd_x=("fwd_x", "mean"), fwd_sd=("fwd_x", "std"))
    out["mkt_quintile_by_trend"] = df.groupby(["trend", "q_mkt"]).agg(n=("fwd_x", "size"), fwd_x=("fwd_x", "mean"))
    out["coins_n"] = df.groupby("coin").size()
    return out
