def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for h in (5, 10, 20):
        for coin, ws in bars.items():
            fr_all = []; per = []
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"].values; n = len(c)
                s = pd.Series(c)
                p5 = s.pct_change(5).values; p10 = s.pct_change(10).values; p20 = s.pct_change(20).values
                lr = np.log(s).diff(); vol = lr.rolling(20).std().values
                tr = df["regime_trend"].values; ag = df["regime_agitation"].values
                reg = np.array([f"{a} {b}" for a, b in zip(tr, ag)])
                # age of current combined regime within window
                age = np.zeros(n); 
                for i in range(n):
                    age[i] = age[i-1] + 1 if i > 0 and reg[i] == reg[i-1] else 1
                # drawdown from 60-day high
                dd60 = (s / s.rolling(60, min_periods=20).max() - 1).values
                ts = pd.to_datetime(df["timestamp"])
                for i in range(0, n - h, h):
                    fr = c[i + h] / c[i] - 1
                    fr_all.append(fr)
                    per.append((w, i, fr, p5[i], p10[i], p20[i], vol[i], reg[i], age[i], dd60[i],
                                ts.iat[i].normalize(), ts.iat[i].year, ts.iat[i].dayofweek))
            if not fr_all: continue
            drift = np.mean(fr_all); sd = np.std(fr_all, ddof=1)
            for (w, i, fr, a5, a10, a20, v, rg, agev, dd, day, yr, dow) in per:
                rows.append(dict(h=h, coin=coin, w=w, ex=fr - drift, sx=(fr - drift) / sd, p5=a5, p10=a10, p20=a20,
                                 vol=v, reg=rg, age=agev, dd60=dd, day=day, yr=yr, dow=dow))
    R = pd.DataFrame(rows)
    def summ(g):
        n = len(g); m = g["ex"].mean()
        d = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((d ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": g["day"].nunique(), "mean_ex": m, "t_dayclust": m / se if se > 0 else np.nan,
                          "mean_sx": g["sx"].mean()})
    fc = R[R.reg == "falling calm"].copy()
    out["fc_by_h_window"] = fc.groupby(["h", "w"]).apply(summ).reset_index().pivot(index="w", columns="h", values="mean_ex")
    out["fc_by_h_year"] = fc.groupby(["h", "yr"]).apply(summ)
    out["fc_by_h_coin"] = fc.groupby(["h", "coin"])["ex"].mean().unstack(0)
    fc["ageq"] = pd.cut(fc["age"], [0, 20, 40, 80, 10000], labels=["<=20", "21-40", "41-80", ">80"])
    out["fc_by_h_age"] = fc.groupby(["h", "ageq"]).apply(summ)
    fc["ddq"] = fc.groupby("h")["dd60"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["fc_by_h_dd60tercile"] = fc.groupby(["h", "ddq"]).apply(summ)
    fc["p10q"] = fc.groupby("h")["p10"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["fc_by_h_p10tercile"] = fc.groupby(["h", "p10q"]).apply(summ)
    fc["volq"] = fc.groupby("h")["vol"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["fc_by_h_vol20tercile"] = fc.groupby(["h", "volq"]).apply(summ)
    # leave-one-window-out for h5 and h20 in falling calm
    lo = []
    for h in (5, 10, 20):
        g = fc[fc.h == h]
        for w in sorted(g.w.unique()):
            lo.append(dict(h=h, w_left=w, mean_ex=g[g.w != w]["ex"].mean()))
    lo = pd.DataFrame(lo)
    out["fc_loo_min_max"] = lo.groupby("h")["mean_ex"].agg(["min", "max"])
    # choppy agitated and rising agitated (thin short cells): by past 5/20 tercile at h5,h10
    for rg in ("choppy agitated", "rising agitated", "falling agitated"):
        g = R[(R.reg == rg) & (R.h.isin([5, 10]))].copy()
        g["dd"] = g.groupby("h")["dd60"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
        out[f"{rg}_h_dd60tercile"] = g.groupby(["h", "dd"]).apply(summ)
    # book: per-regime daily book return
    brows = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            b = bars[coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.normalize()
            last = b.groupby("day").last()
            d = d.copy(); d["day"] = pd.to_datetime(d["day"]).dt.normalize()
            d = d.set_index("day").join(last[["postRebalance_current_allocation", "regime_trend", "regime_agitation"]])
            d["pos_prev"] = d["postRebalance_current_allocation"].shift(1)
            brows.append(d.assign(coin=coin, w=w))
    B = pd.concat(brows)
    B = B[B["pos_prev"].abs() > 1e-6]
    out["book_days_in_pos"] = pd.Series({"n": len(B), "mean_book_ret_bps": B["book_return"].mean() * 1e4,
                                         "mean_coin_ret_bps": B["coin_return"].mean() * 1e4,
                                         "mean_pos": B["pos_prev"].mean()})
    return out
