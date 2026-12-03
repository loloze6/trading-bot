def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [1, 3, 5, 10, 20]
    drift = {}
    for coin, wins in bars.items():
        for h in hs:
            vals = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            v = df["volume"].astype(float)
            m1 = v.rolling(30).mean()
            m0 = v.shift(30).rolling(30).mean()
            lr = np.log(m1 / m0)
            lr10 = np.log(v.rolling(10).mean() / v.shift(10).rolling(20).mean())
            c = df["close"].values
            ret30 = pd.Series(c).pct_change(30)
            ts = pd.to_datetime(df["timestamp"])
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            for h in hs:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not ra.iloc[i] or np.isnan(lr.iloc[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=ts.iloc[i].year, lr=lr.iloc[i],
                                     lr10=lr10.iloc[i], ret30=ret30.iloc[i], fc=df["forecast"].iloc[i],
                                     r=r, ex=r - drift[(coin, h)], day=ts.iloc[i].normalize()))
    R = pd.DataFrame(rows)
    out = {}
    # correlation lr vs excess, per horizon, and quintiles
    s = []
    for h in hs:
        d = R[R.h == h]
        rho, p = stats.spearmanr(d.lr, d.ex)
        d = d.copy(); d["q"] = pd.qcut(d.lr, 5, labels=False)
        g = d.groupby("q")["ex"].mean()
        top_bot = d[d.q == 4].ex.values; bot = d[d.q == 0].ex.values
        t = stats.ttest_ind(top_bot, bot, equal_var=False).statistic
        s.append(dict(h=h, n=len(d), days=d.day.nunique(), rho=rho, q0=g[0], q1=g[1], q2=g[2], q3=g[3], q4=g[4],
                      t_q4_minus_q0=t, mean_ex=d.ex.mean(), mean_r=d.r.mean()))
    out["by_horizon_volgrowth_quintiles"] = pd.DataFrame(s)
    d5 = R[R.h == 5].copy()
    d5["q"] = pd.qcut(d5.lr, 3, labels=False)
    out["h5_coin_tercile_ex"] = d5.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean")
    out["h5_coin_n"] = d5.groupby("coin").size()
    out["h5_year_tercile_ex"] = d5.pivot_table(index="year", columns="q", values="ex", aggfunc="mean")
    out["h5_year_n"] = d5.groupby("year").size()
    # other situations: short-term volume growth and 30d return
    s2 = []
    for h in hs:
        d = R[R.h == h].dropna(subset=["lr10", "ret30"])
        for var in ["lr10", "ret30"]:
            rho, p = stats.spearmanr(d[var], d.ex)
            dd = d.copy(); dd["q"] = pd.qcut(dd[var], 5, labels=False)
            g = dd.groupby("q")["ex"].mean()
            t = stats.ttest_ind(dd[dd.q == 4].ex, dd[dd.q == 0].ex, equal_var=False).statistic
            s2.append(dict(var=var, h=h, n=len(d), rho=rho, q0=g[0], q4=g[4], t_q4_minus_q0=t))
    out["other_vars"] = pd.DataFrame(s2)
    # interaction: vol growth high and ret30 high
    d = R[R.h == 5].dropna(subset=["ret30"]).copy()
    d["vq"] = pd.qcut(d.lr, 2, labels=["vlow", "vhigh"]); d["rq"] = pd.qcut(d.ret30, 2, labels=["rlow", "rhigh"])
    out["h5_vol_x_ret30_ex"] = d.pivot_table(index="vq", columns="rq", values="ex", aggfunc="mean")
    return out
