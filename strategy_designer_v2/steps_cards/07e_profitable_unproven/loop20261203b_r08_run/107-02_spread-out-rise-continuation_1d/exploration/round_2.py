def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # 1) Book on daily returns, split: in-regime vs held after regime left; by coin; leave-one-coin-out
    drows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.copy()
            ts = pd.to_datetime(b["timestamp"])
            nxt = b["close"].shift(-1) / b["close"] - 1
            pos = b["postRebalance_current_allocation"].fillna(0)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            g = (pos * nxt).dropna()
            drows.append(pd.DataFrame(dict(coin=c, win=w, yr=ts.dt.year, g=pos * nxt, pos=pos, rc=rc,
                                           trend=b["regime_trend"], agi=b["regime_agitation"])).dropna())
    D = pd.concat(drows)
    P = D[D.pos.abs() > 0]
    out["pos_bars_by_state"] = P.groupby(["trend", "agi"])["g"].agg(["count", "sum", "mean"])
    out["gain_by_year"] = P.groupby("yr")["g"].agg(["count", "sum", "mean"])
    lo = {}
    for c in D.coin.unique():
        s = P[P.coin != c]["g"]
        lo["without_" + c] = pd.Series(dict(sum=s.sum(), mean=s.mean(), t=s.mean() / s.std() * np.sqrt(len(s))))
    out["leave_coin_out"] = pd.DataFrame(lo).T

    # 2) Regime grid cells at 10 and 20 days with a finer set of predictors, Welch tercile spreads
    res = {}
    for H in [5, 10, 20]:
        cells = []
        for c, ws in bars.items():
            allh = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(b) - H, H)
                allh.extend(list(cl[idx + H] / cl[idx] - 1))
            mh = np.mean(allh)
            for w, b in ws.items():
                cl = b["close"]; r1 = cl.pct_change()
                rise20 = cl / cl.shift(20) - 1
                vol20 = r1.rolling(20).std() * np.sqrt(20)
                up20 = (r1 > 0).rolling(20).mean()
                up10 = (r1 > 0).rolling(10).mean()
                pos20 = r1.clip(lower=0).rolling(20).sum()
                top3 = r1.clip(lower=0).rolling(20).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
                steady = 1 - top3 / pos20
                steady_z = (steady - steady.rolling(60, min_periods=20).mean()) / steady.rolling(60, min_periods=20).std()
                rise_z = rise20 / vol20
                rise5 = cl / cl.shift(5) - 1
                rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
                for i in range(0, len(b) - H, H):
                    if not rc.iloc[i]:
                        continue
                    cells.append(dict(day=str(b["timestamp"].iloc[i])[:10], coin=c,
                                      ex=cl.iloc[i + H] / cl.iloc[i] - 1 - mh,
                                      steady=steady.iloc[i], steady_z=steady_z.iloc[i],
                                      rise=rise20.iloc[i], rise_z=rise_z.iloc[i], up20=up20.iloc[i],
                                      up10=up10.iloc[i], rise5=rise5.iloc[i], f=b["forecast"].iloc[i]))
        cd = pd.DataFrame(cells).dropna()
        d = {"n": len(cd), "days": cd.day.nunique()}
        for v in ["steady", "steady_z", "rise", "rise_z", "up20", "up10", "rise5", "f"]:
            sl = stats.linregress(cd[v], cd.ex)
            d["t_slope_" + v] = sl.slope / sl.stderr
            q = cd[v].quantile([1/3, 2/3]).values
            d["top_minus_bot_" + v] = cd[cd[v] > q[1]].ex.mean() - cd[cd[v] <= q[0]].ex.mean()
        # steady_z controlling for rise_z
        X = np.column_stack([np.ones(len(cd)), cd.steady_z, cd.rise_z])
        beta, *_ = np.linalg.lstsq(X, cd.ex.values, rcond=None)
        e = cd.ex.values - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(cd) - 3)
        d["t_steadyz_given_risez"] = beta[1] / np.sqrt(cov[1, 1])
        d["t_risez_given_steadyz"] = beta[2] / np.sqrt(cov[2, 2])
        res[H] = pd.Series(d)
        if H == 10:
            out["cells10_by_coin"] = cd.groupby("coin").apply(
                lambda x: pd.Series(dict(n=len(x), ex=x.ex.mean(), corr_steadyz=x[["steady_z", "ex"]].corr().iloc[0, 1],
                                         corr_risez=x[["rise_z", "ex"]].corr().iloc[0, 1])))
    out["grid_predictors"] = pd.DataFrame(res)
    return out
