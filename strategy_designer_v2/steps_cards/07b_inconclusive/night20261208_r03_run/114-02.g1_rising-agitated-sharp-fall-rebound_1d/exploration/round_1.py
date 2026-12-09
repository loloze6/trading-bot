def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            r1 = pd.Series(c).pct_change().values
            sd = pd.Series(r1).rolling(20).std().values
            fall = np.where(r1 < 0, -r1 / sd, 0.0)
            ts = pd.to_datetime(b["timestamp"])
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            for h in [1, 2, 3, 5]:
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ret=c[i + h] / c[i] - 1,
                                     fall=fall[i], trend=tr[i], ag=ag[i],
                                     dom=ts.iloc[i].day, yr=ts.iloc[i].year))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    d["reg"] = (d.trend == "rising") & (d.ag == "agitated")
    d["rg"] = d.trend + "_" + d.ag

    def tt(x):
        x = x.dropna()
        n = len(x)
        if n < 3:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": x.mean() * 100,
                          "t": x.mean() / (x.std(ddof=1) / np.sqrt(n))})

    cases = d[(d.fall > 0) & d.reg]
    out["inreg_falls_by_h"] = cases.groupby("h")["ex"].apply(tt).unstack()
    c1 = cases[cases.h == 1].copy()
    out["h1_by_coin"] = c1.groupby("coin")["ex"].apply(tt).unstack()
    out["h1_by_year"] = c1.groupby("yr")["ex"].apply(tt).unstack()
    c1["q"] = pd.qcut(c1["fall"], 4, labels=False, duplicates="drop")
    out["h1_by_fall_quartile"] = c1.groupby("q")["ex"].apply(tt).unstack()
    c3 = cases[cases.h == 3].copy()
    c3["q"] = pd.qcut(c3["fall"], 4, labels=False, duplicates="drop")
    out["h3_by_fall_quartile"] = c3.groupby("q")["ex"].apply(tt).unstack()
    out["h1_falls_by_regime"] = d[(d.h == 1) & (d.fall > 0)].groupby("rg")["ex"].apply(tt).unstack()
    out["h3_falls_by_regime"] = d[(d.h == 3) & (d.fall > 0)].groupby("rg")["ex"].apply(tt).unstack()
    r1 = d[(d.h == 1) & d.reg].copy()
    r1["tom"] = r1.dom.isin([1, 2, 3, 28, 29, 30, 31])
    r1["isfall"] = r1.fall > 0
    out["h1_inreg_turn_of_month_x_fall"] = r1.groupby(["tom", "isfall"])["ex"].apply(tt).unstack()
    return out
