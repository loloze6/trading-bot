import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = [3, 5, 10]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1)) if len(rs) > 2 else (np.nan, np.nan)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            f = b["forecast"].fillna(0).values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            ret = pd.Series(c).pct_change()
            sd20 = ret.rolling(20).std().values
            z = (pd.Series(c) / pd.Series(c).shift(3) - 1).values / (sd20 * np.sqrt(3))
            # cases like the verdict: forecast drops >=2 below its lowest short level since last bet; once per 10-bar cell
            for h in H:
                n = len(b)
                low = 0.0
                for cell in range(0, n, 10):
                    taken = False
                    for i in range(cell, min(cell + 10, n)):
                        if f[i] >= 0:
                            low = 0.0
                            continue
                        if not taken and f[i] <= low - 2 and i + h < n:
                            m, s = drift[(coin, h)]
                            fwd = c[i + h] / c[i] - 1
                            rows.append(dict(coin=coin, window=w, year=yr[i], h=h, f=-f[i], z=z[i],
                                             unus=-(fwd - m), tot=-fwd, strength=-(fwd - m) / s, day=day[i]))
                            taken = True
                            low = f[i]
                        low = min(low, f[i]) if taken else low
    d = pd.DataFrame(rows)
    def summ(g):
        n = len(g)
        dd = g.groupby("day").unus.sum()
        nd = len(dd)
        m = g.unus.mean()
        se = np.sqrt(((dd - dd.index.map(lambda x: 0)) .pow(0)).sum()) if False else None
        # day-grouped t: sum of deviations per day
        dev = (g.unus - m).groupby(g.day).sum()
        se = np.sqrt((dev ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series(dict(n=n, days=nd, unus=m, t=m / se if se else np.nan,
                              total=g.tot.mean(), strength=g.strength.mean()))
    out = {}
    out["by_h"] = d.groupby("h").apply(summ)
    d10 = d[d.h == 10].copy()
    d10["fq"] = pd.qcut(d10.f, 4, duplicates="drop")
    out["h10_by_forecast_quartile"] = d10.groupby("fq").apply(summ)
    d10["zb"] = pd.cut(d10.z, [-99, -1.5, -1, -0.5, 0, 99])
    out["h10_by_scaled_fall"] = d10.groupby("zb").apply(summ)
    out["h10_by_coin"] = d10.groupby("coin").apply(summ)
    out["h10_by_year"] = d10.groupby("year").apply(summ)
    for h in H:
        g = d[d.h == h]
        sl = stats.linregress(g.f, g.unus)
        out[f"slope_f_h{h}"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
        g2 = g.dropna(subset=["z"])
        sl2 = stats.linregress(-g2.z, g2.unus)
        out[f"slope_z_h{h}"] = f"slope {sl2.slope:.5f} t {sl2.slope/sl2.stderr:.2f} n {len(g2)}"
    d5 = d[d.h == 5].copy()
    d5["fq"] = pd.qcut(d5.f, 4, duplicates="drop")
    out["h5_by_forecast_quartile"] = d5.groupby("fq").apply(summ)
    return out
