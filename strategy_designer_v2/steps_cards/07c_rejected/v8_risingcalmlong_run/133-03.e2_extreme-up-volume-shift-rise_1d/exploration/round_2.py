def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values
            up = np.r_[np.nan, (c[1:] > c[:-1]).astype(float)]
            upv = pd.Series(np.where(up == 1, v, 0.0)); vv = pd.Series(v)
            s10 = upv.rolling(10).sum() / vv.rolling(10).sum()
            s30 = upv.rolling(30).sum() / vv.rolling(30).sum()
            r10 = pd.Series(c).pct_change(10)
            raw = b.get("debug_info.components.upvol_shift.last_history_value")
            n = len(b)
            for h in [3, 5]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, h=h, ts=b["timestamp"].iloc[i], ret=c[i+h]/c[i]-1,
                        rc=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                        raw=raw.iloc[i] if raw is not None else np.nan, fc=b["forecast"].iloc[i],
                        s10=s10.iloc[i], s30=s30.iloc[i], r10=r10.iloc[i]))
    df = pd.DataFrame(rows)
    df["ex"] = df.ret - df.groupby(["coin", "h"]).ret.transform("mean")
    df["day"] = pd.to_datetime(df.ts).dt.floor("D")
    df["sh"] = df.s10 - df.s30
    rc = df[df.rc].dropna(subset=["s10", "r10"]).copy()

    def tday(s, days):
        g = (s - s.mean()).groupby(days).sum(); D = len(g)
        if D < 3: return np.nan
        return s.mean() / (np.sqrt((g**2).sum() * D/(D-1)) / len(s))

    tab = []
    for h in [3, 5]:
        x = rc[rc.h == h]
        for var in ["raw", "fc", "s10", "sh", "r10"]:
            y = x.dropna(subset=[var])
            q = pd.qcut(y[var].rank(method="first"), 5, labels=False)
            for k in [0, 4]:
                g = y[q == k]
                tab.append(dict(h=h, var=var, q=k, n=len(g), days=g.day.nunique(), ex=g.ex.mean(), t=tday(g.ex, g.day)))
            tab.append(dict(h=h, var=var, q=-1, n=len(y), days=0, ex=stats.spearmanr(y[var], y.ex)[0], t=np.nan))
    out["top_bottom_quintiles (q=-1 ex=spearman)"] = pd.DataFrame(tab).round(4)

    # does the share add beyond the 10-day return? OLS ex ~ s10z + r10z, h=5 and 3
    reg = []
    for h in [3, 5]:
        x = rc[rc.h == h].dropna(subset=["s10", "r10", "sh"])
        for vars_ in [["s10", "r10"], ["sh", "r10"]]:
            X = x[vars_].apply(lambda z: (z - z.mean())/z.std())
            X = np.c_[np.ones(len(X)), X.values]
            beta, *_ = np.linalg.lstsq(X, x.ex.values, rcond=None)
            res = x.ex.values - X @ beta
            se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * res.var(ddof=X.shape[1]))
            reg.append(dict(h=h, model="+".join(vars_), b_share=beta[1], t_share=beta[1]/se[1], b_r10=beta[2], t_r10=beta[2]/se[2], n=len(x)))
    out["regression"] = pd.DataFrame(reg).round(4)
    out["corr_s10_r10"] = float(rc[rc.h == 5][["s10", "r10"]].corr().iloc[0, 1])

    # s10 top quintile at h=5 by coin and by year
    x = rc[rc.h == 5].copy()
    x["q"] = pd.qcut(x.s10.rank(method="first"), 5, labels=False)
    out["s10_h5_by_coin"] = x.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), top=g[g.q == 4].ex.mean(), bot=g[g.q == 0].ex.mean(), rho=stats.spearmanr(g.s10, g.ex)[0]))).round(4)
    out["s10_h5_by_year"] = x.groupby(pd.to_datetime(x.ts).dt.year).apply(lambda g: pd.Series(dict(n=len(g), top=g[g.q == 4].ex.mean(), bot=g[g.q == 0].ex.mean(), rho=stats.spearmanr(g.s10, g.ex)[0]))).round(4)
    return out
