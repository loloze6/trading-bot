import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    allgrid = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; v = b["volume"].values
            n = len(b)
            prevhigh = pd.Series(h).shift(1).rolling(6).max().values
            prevlow = pd.Series(l).shift(1).rolling(6).min().values
            vr = (pd.Series(v) / pd.Series(v).shift(1).rolling(30).mean()).values
            ts = pd.to_datetime(b["timestamp"])
            for t in range(0, n, 3):
                rec = {"coin": coin, "w": w, "t": t, "day": ts.iloc[t].floor("D"),
                       "year": ts.iloc[t].year,
                       "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t]}
                for hh in (1, 3, 6, 12):
                    rec[f"r{hh}"] = c[t+hh]/c[t]-1 if t+hh < n else np.nan
                rec["brk"] = (c[t]-prevhigh[t])/prevhigh[t] if not np.isnan(prevhigh[t]) else np.nan
                rec["sweep"] = (h[t] > prevhigh[t]) and (c[t] <= prevhigh[t]) if not np.isnan(prevhigh[t]) else False
                rec["vr"] = vr[t]
                rec["fc"] = b["forecast"].iloc[t]
                rows.append(rec)
    df = pd.DataFrame(rows)
    for hh in (1, 3, 6, 12):
        df[f"x{hh}"] = df[f"r{hh}"] - df.groupby("coin")[f"r{hh}"].transform("mean")
    br = df[df["brk"] > 0].copy()

    def tday(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return (len(s), np.nan, np.nan, 0)
        dev = s.groupby("day")[col].sum()
        m = s[col].mean()
        k = s.groupby("day")[col].count()
        # day-summed t
        d = s.assign(dv=s[col]-0).groupby("day")["dv"].sum()
        se = np.sqrt((d**2).sum() - (d.sum()**2)/len(d)) / len(s) * np.sqrt(len(d)/(len(d)-1)) if len(d) > 1 else np.nan
        return (len(s), m, m/se if se else np.nan, len(d))

    def tab(g, col="x3"):
        out = {}
        for k, s in g:
            n, m, t, d = tday(s, col)
            out[k] = {"n": n, "mean%": m*100, "t": t, "days": d}
        return pd.DataFrame(out).T

    res = {}
    res["horizons"] = pd.DataFrame({f"x{hh}": dict(zip(["n","mean%","t","days"], [tday(br, f"x{hh}")[0], tday(br, f"x{hh}")[1]*100, tday(br, f"x{hh}")[2], tday(br, f"x{hh}")[3]])) for hh in (1,3,6,12)}).T
    res["by_coin"] = tab(br.groupby("coin"))
    res["by_window"] = tab(br.groupby("w"))
    res["by_trend"] = tab(br.groupby("trend"))
    res["by_agit"] = tab(br.groupby("agit"))
    res["by_trend_agit"] = tab(br.groupby(["trend","agit"]))
    br["vq"] = pd.qcut(br["vr"], 5, labels=False, duplicates="drop")
    res["by_volq"] = tab(br.groupby("vq"))
    res["by_volq_x12"] = tab(br.groupby("vq"), "x12")
    br["dq"] = pd.qcut(br["brk"], 5, labels=False, duplicates="drop")
    res["by_depthq"] = tab(br.groupby("dq"))
    sw = df[df["sweep"]]
    res["sweep_reclaim_x3"] = tab(sw.groupby("trend"))
    res["sweep_all"] = pd.DataFrame({f"x{hh}": dict(zip(["n","mean%","t","days"], tday(sw, f"x{hh}"))) for hh in (1,3,6,12)}).T
    return res
