def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s10 = r.rolling(10).std(); s90 = r.rolling(90).std()
            ratio = s10 / s90 - 1
            ret10b = c / c.shift(10) - 1
            n = len(b)
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, fwd=fwd.iloc[i], ratio=ratio.iloc[i],
                                     past=ret10b.iloc[i], fc=b["forecast"].iloc[i],
                                     reg=f'{b["regime_trend"].iloc[i]} {b["regime_agitation"].iloc[i]}',
                                     ts=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["fwd"])
    d["ex"] = d["fwd"] - d.groupby(["coin", "h"])["fwd"].transform("mean")
    out = {}
    def summ(g):
        g = g.dropna(subset=["ratio"])
        if len(g) < 8: return pd.Series(dict(n=len(g)))
        sl = stats.linregress(g["ratio"], g["ex"])
        return pd.Series(dict(n=len(g), mean_ex=g["ex"].mean(), t_mean=stats.ttest_1samp(g["ex"], 0).statistic,
                              slope=sl.slope, t_slope=sl.slope / sl.stderr))
    out["by_regime_h"] = d.groupby(["h", "reg"]).apply(summ).round(4)
    cc = d[(d.reg == "choppy calm") & d.ratio.notna()].copy()
    cc["wid"] = cc["ratio"] > 0
    cc["past_up"] = cc["past"] > 0
    out["cc_widening_by_pastsign"] = cc[cc.wid].groupby(["h", "past_up"]).apply(summ).round(4)
    cc["q"] = cc.groupby("h")["ratio"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["cc_quartile"] = cc.groupby(["h", "q"])["ex"].agg(["count", "mean"]).round(4)
    out["cc_q_pastsign_h10"] = cc[cc.h == 10].groupby(["q", "past_up"])["ex"].agg(["count", "mean"]).round(4)
    cc["year"] = pd.to_datetime(cc["ts"]).dt.year
    out["cc_wid_year_h10"] = cc[(cc.h == 10) & cc.wid].groupby("year")["ex"].agg(["count", "mean"]).round(4)
    out["cc_wid_coin_h10"] = cc[(cc.h == 10) & cc.wid].groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    # signed: widening times past direction -> continuation?
    g = cc[(cc.h == 10)].dropna(subset=["past"])
    g = g.assign(sig=g["ratio"].clip(lower=0) * np.sign(g["past"]))
    sl = stats.linregress(g["sig"], g["ex"])
    out["cc_h10_slope_ex_on_widening_x_pastsign"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
    return out
