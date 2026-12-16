def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    recs = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            ret10 = c / c.shift(10) - 1
            er = (c - c.shift(10)).abs() / c.diff().abs().rolling(10).sum()
            up10 = (r1 > 0).rolling(10).mean()
            up20 = (r1 > 0).rolling(20).mean()
            ret20 = c / c.shift(20) - 1
            vol20 = r1.rolling(20).std()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            n = len(df)
            for i in range(n):
                row = dict(coin=coin, win=w, pos=i, rc=bool(rc.iloc[i]), er=er.iloc[i], ret10=ret10.iloc[i],
                           up10=up10.iloc[i], up20=up20.iloc[i], ret20=ret20.iloc[i], vol20=vol20.iloc[i],
                           fc=df["forecast"].iloc[i], day=str(df["timestamp"].iloc[i])[:10])
                for h in H:
                    row[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                recs.append(row)
    d = pd.DataFrame(recs)
    d = d[d.rc & d.er.notna() & d.ret20.notna()]
    out = {}
    # slopes by horizon on non-overlapping grid, several signals
    rows = []
    for h in H:
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()]
        for sig, sub in [("er|climb", g[g.ret10 > 0]), ("up10 all", g), ("up20 all", g), ("ret10 all", g), ("ret20 all", g)]:
            col = sig.split("|")[0].split(" ")[0]
            x = sub[col]; y = sub[f"f{h}"]
            if len(sub) > 10:
                sl = stats.linregress(x, y)
                q = pd.qcut(x.rank(method="first"), 5, labels=False)
                rows.append(dict(h=h, sig=sig, n=len(sub), slope_t=sl.slope / sl.stderr, corr=sl.rvalue,
                                 top=y[q == 4].mean(), bot=y[q == 0].mean()))
    out["slopes"] = pd.DataFrame(rows)
    # up20 controlling ret20 (residual) at 5 and 10
    rows = []
    for h in [5, 10, 20]:
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()].dropna(subset=["up20", "ret20", "vol20"])
        X = np.column_stack([np.ones(len(g)), g.up20, g.ret20 / g.vol20])
        b, *_ = np.linalg.lstsq(X, g[f"f{h}"].values, rcond=None)
        res = g[f"f{h}"].values - X @ b
        cov = np.linalg.inv(X.T @ X) * res.var(ddof=3)
        rows.append(dict(h=h, n=len(g), t_up20=b[1] / np.sqrt(cov[1, 1]), t_ret20z=b[2] / np.sqrt(cov[2, 2])))
    out["multi"] = pd.DataFrame(rows)
    g = d[(d.pos % 5 == 0) & d.f5.notna() & (d.ret10 > 0)]
    out["er_q_by_coin_f5"] = g.assign(q=pd.qcut(g.er.rank(method="first"), 3, labels=["lo", "mid", "hi"])).pivot_table(index="coin", columns="q", values="f5", aggfunc="mean")
    out["er_q_by_year_f5"] = g.assign(y=g.day.str[:4], q=pd.qcut(g.er.rank(method="first"), 3, labels=["lo", "mid", "hi"])).pivot_table(index="y", columns="q", values="f5", aggfunc=["mean", "count"])
    g10 = d[(d.pos % 10 == 0) & d.f10.notna()]
    out["up20_quint_f10"] = g10.groupby(pd.qcut(g10.up20.rank(method="first"), 5, labels=False))[["up20", "ret20", "f10", "f5"]].mean()
    return out
