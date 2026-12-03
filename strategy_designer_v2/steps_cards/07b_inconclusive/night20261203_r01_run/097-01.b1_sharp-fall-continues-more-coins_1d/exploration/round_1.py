import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = [3, 5, 10, 15, 20]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1)) if rs else (np.nan, np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(20).std()
            r3 = c / c.shift(3) - 1
            z = r3 / (sd * np.sqrt(3))
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b) - h, h):
                    if ra.iloc[i] and not np.isnan(z.iloc[i]) and not np.isnan(fwd.iloc[i]):
                        m, s = drift[(coin, h)]
                        rows.append(dict(coin=coin, window=w, year=yr.iloc[i], h=h, z=z.iloc[i],
                                         fall=z.iloc[i] < 0,
                                         unus_short=-(fwd.iloc[i] - m), tot_short=-fwd.iloc[i],
                                         strength=-(fwd.iloc[i] - m) / s,
                                         day=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)
    def summ(g):
        n = len(g)
        m = g.unus_short.mean()
        t = m / (g.unus_short.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series(dict(n=n, unus=m, t=t, total=g.tot_short.mean(), strength=g.strength.mean()))
    out = {}
    out["by_h_fall_vs_rise"] = d.groupby(["h", "fall"]).apply(summ)
    f10 = d[(d.h == 10)].copy()
    f10["zb"] = pd.cut(f10.z, [-99, -2, -1, -0.5, 0, 0.5, 1, 99])
    out["h10_by_zbucket"] = f10.groupby("zb").apply(summ)
    ff = f10[f10.fall]
    out["h10_fall_by_coin"] = ff.groupby("coin").apply(summ)
    out["h10_fall_by_year"] = ff.groupby("year").apply(summ)
    out["h10_all_by_coin"] = f10.groupby("coin").apply(summ)
    for h in [5, 10, 20]:
        g = d[(d.h == h) & d.fall]
        sl = stats.linregress(-g.z, g.unus_short)
        out[f"slope_h{h}"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
    # regime share by coin
    out["ra_days_by_coin"] = pd.Series({c: sum(((b.regime_trend=="rising")&(b.regime_agitation=="agitated")).sum() for b in w.values()) for c, w in data["bars"].items()})
    return out
