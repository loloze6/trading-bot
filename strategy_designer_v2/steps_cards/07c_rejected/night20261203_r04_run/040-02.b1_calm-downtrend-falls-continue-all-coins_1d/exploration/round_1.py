import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            rr = ((b["high"] - b["low"]) / c).rolling(30, min_periods=20).mean()
            r3 = c / c.shift(3) - 1
            sc = r3 / rr
            r10 = c / c.shift(10) - 1
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, win=w, h=h, ts=b["timestamp"].iloc[i],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     sc=sc.iloc[i], r10=r10.iloc[i],
                                     fwd=c.iloc[i + h] / c.iloc[i] - 1,
                                     ex=(c.iloc[i + h] / c.iloc[i] - 1) - drift[(coin, h)],
                                     st=((c.iloc[i + h] / c.iloc[i] - 1) - drift[(coin, h)]) / usual[(coin, h)]))
    d = pd.DataFrame(rows).dropna(subset=["sc"])
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    fc = d[(d.trend == "falling") & (d.agit == "calm")].copy()

    def tday(x):
        s = x.groupby("day")["ex"].sum()
        n = len(s)
        if n < 3: return np.nan
        return s.mean() / (s.std(ddof=1) / np.sqrt(n))

    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex_pct=100 * g["ex"].mean(), strength=g["st"].mean(),
                              t_days=tday(g), up_share=(g["fwd"] > 0).mean()))

    out = {}
    # by horizon, falls vs rises in falling calm
    fc["side3"] = np.where(fc["sc"] < 0, "fell3d", "rose3d")
    out["fc_by_h_side"] = fc.groupby(["h", "side3"]).apply(summ)
    # quintiles of scaled return, h=3 and 5
    for h in [3, 10]:
        g = fc[fc.h == h].copy()
        g["q"] = pd.qcut(g["sc"], 5, labels=False)
        out[f"fc_h{h}_by_sc_quintile"] = g.groupby("q").apply(
            lambda x: pd.concat([summ(x), pd.Series(dict(sc_mean=x["sc"].mean()))]))
    # falls only, h=3, by coin and by year
    f3 = fc[(fc.h == 3) & (fc.sc < 0)]
    out["fall_h3_by_coin"] = f3.groupby("coin").apply(summ)
    out["fall_h3_by_year"] = f3.groupby("year").apply(summ)
    # falls in other regimes for comparison, h=3
    a3 = d[(d.h == 3) & (d.sc < 0)].copy()
    a3["reg"] = a3.trend + "_" + a3.agit
    out["fall_h3_all_regimes"] = a3.groupby("reg").apply(summ)
    # in falling calm: 10-day return context (deeper fall over 10d) h=3, falls
    g = fc[(fc.h == 3)].copy()
    g["q10"] = pd.qcut(g["r10"], 4, labels=False)
    out["fc_h3_by_r10_quartile"] = g.groupby("q10").apply(
        lambda x: pd.concat([summ(x), pd.Series(dict(r10_mean=x["r10"].mean()))]))
    return out
