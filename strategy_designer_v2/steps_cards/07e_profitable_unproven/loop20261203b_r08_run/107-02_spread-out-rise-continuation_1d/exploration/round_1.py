def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # per-coin mean daily return over all windows
    rows = []
    for c, ws in bars.items():
        allr = []
        for w, b in ws.items():
            r = b["close"].pct_change().shift(-1)
            allr.append(r.dropna())
        md = pd.concat(allr).mean()
        for w, b in ws.items():
            b = b.copy()
            nxt = b["close"].shift(-1) / b["close"] - 1
            pos = b["postRebalance_current_allocation"].fillna(0)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            g = pos * nxt
            rows.append(dict(coin=c, win=w, md=md, regime_bars=int(rc.sum()),
                             pos_bars=int((pos.abs() > 0).sum()),
                             gain=float(g.sum()), drift_part=float((pos * md).sum()),
                             timing=float((pos * (nxt - md)).sum()),
                             yr=pd.to_datetime(b["timestamp"]).dt.year.iloc[len(b)//2]))
    df = pd.DataFrame(rows)
    out["by_coin"] = df.groupby("coin")[["regime_bars", "pos_bars", "gain", "drift_part", "timing"]].sum()
    out["by_window"] = df.groupby("win")[["regime_bars", "pos_bars", "gain", "drift_part", "timing"]].sum()
    out["totals"] = df[["gain", "drift_part", "timing"]].sum()

    # grid analysis at several horizons, regime cells; raw steadiness recomputed and 20d rise
    res = []
    for H in [3, 5, 10, 20]:
        cells = []
        for c, ws in bars.items():
            allh = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(b) - H, H)
                allh.extend(list(cl[idx + H] / cl[idx] - 1))
            mh = np.mean(allh)
            for w, b in ws.items():
                cl = b["close"]
                r1 = cl.pct_change()
                rise20 = cl / cl.shift(20) - 1
                pos20 = r1.clip(lower=0).rolling(20).sum()
                top3 = r1.clip(lower=0).rolling(20).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
                updays = (r1 > 0).rolling(20).sum() / 20
                steady = 1 - top3 / pos20
                rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
                for i in range(0, len(b) - H, H):
                    if not rc.iloc[i]:
                        continue
                    cells.append(dict(H=H, day=str(b["timestamp"].iloc[i])[:10],
                                      ex=cl.iloc[i + H] / cl.iloc[i] - 1 - mh,
                                      tot=cl.iloc[i + H] / cl.iloc[i] - 1,
                                      f=b["forecast"].iloc[i], steady=steady.iloc[i],
                                      rise=rise20.iloc[i], up=updays.iloc[i]))
        cd = pd.DataFrame(cells).dropna()
        on = cd[cd.f > 0]; off = cd[cd.f <= 0]
        d = dict(H=H, n=len(cd), n_on=len(on), ex_on=on.ex.mean(), ex_off=off.ex.mean(),
                 tot_on=on.tot.mean(), tot_off=off.tot.mean(),
                 t_on_off=stats.ttest_ind(on.ex, off.ex, equal_var=False).statistic if len(on) > 2 else np.nan,
                 ex_all=cd.ex.mean(), t_all=stats.ttest_1samp(cd.ex, 0).statistic)
        for v in ["steady", "rise", "up"]:
            d["corr_" + v] = stats.spearmanr(cd[v], cd.ex).correlation
        # steady top vs bottom half
        med = cd.steady.median()
        d["ex_steady_hi"] = cd[cd.steady > med].ex.mean(); d["ex_steady_lo"] = cd[cd.steady <= med].ex.mean()
        medr = cd.rise.median()
        d["ex_rise_hi"] = cd[cd.rise > medr].ex.mean(); d["ex_rise_lo"] = cd[cd.rise <= medr].ex.mean()
        res.append(d)
    out["grid"] = pd.DataFrame(res).set_index("H").T

    # trades concentration
    tr = []
    for c, ws in data["trades"].items():
        for w, t in ws.items():
            if len(t):
                tt = t.copy(); tt["coin"] = c; tr.append(tt)
    T = pd.concat(tr)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series(dict(n=len(T), sum=p.sum(), top3=p.head(3).sum(), top5=p.head(5).sum(),
                                   win_share=(p > 0).mean(), mean=p.mean(), median=p.median(),
                                   dur_days_mean=T["duration_minutes"].mean() / 1440))
    out["trades_by_coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "sum", "mean"])
    return out
